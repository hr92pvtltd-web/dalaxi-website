import Anthropic from "@anthropic-ai/sdk";
import {
  ANALYSIS_OUTPUT_SCHEMA,
  SENTINEL_SYSTEM_PROMPT,
  type SentinelReport,
} from "./rules";

const MODEL = "claude-opus-4-7";

let _client: Anthropic | null = null;
function client(): Anthropic {
  if (_client) return _client;
  const apiKey = process.env.ANTHROPIC_API_KEY;
  if (!apiKey) {
    throw new Error(
      "ANTHROPIC_API_KEY is not set. Add it to .env.local before running Clause Sentinel.",
    );
  }
  _client = new Anthropic({ apiKey });
  return _client;
}

export interface AnalyzeResult {
  report: SentinelReport;
  usage: {
    input_tokens: number;
    output_tokens: number;
    cache_read_input_tokens: number;
    cache_creation_input_tokens: number;
  };
}

export async function analyzeContract(
  contractText: string,
  filename: string,
): Promise<AnalyzeResult> {
  const response = await client().messages.create({
    model: MODEL,
    max_tokens: 16000,
    system: [
      {
        type: "text",
        text: SENTINEL_SYSTEM_PROMPT,
        cache_control: { type: "ephemeral" },
      },
    ],
    output_config: {
      format: {
        type: "json_schema",
        schema: ANALYSIS_OUTPUT_SCHEMA,
      },
    },
    messages: [
      {
        role: "user",
        content: [
          {
            type: "text",
            text: `Filename: ${filename}\n\n--- BEGIN CONTRACT TEXT ---\n${contractText}\n--- END CONTRACT TEXT ---\n\nProduce the JSON report.`,
          },
        ],
      },
    ],
  } as Anthropic.MessageCreateParamsNonStreaming);

  const textBlock = response.content.find((b) => b.type === "text");
  if (!textBlock || textBlock.type !== "text") {
    throw new Error("Model did not return a text block");
  }

  let parsed: SentinelReport;
  try {
    parsed = JSON.parse(textBlock.text);
  } catch (err) {
    throw new Error(
      `Could not parse model output as JSON: ${(err as Error).message}\n\nRaw: ${textBlock.text.slice(0, 500)}`,
    );
  }

  return {
    report: parsed,
    usage: {
      input_tokens: response.usage.input_tokens,
      output_tokens: response.usage.output_tokens,
      cache_read_input_tokens: response.usage.cache_read_input_tokens ?? 0,
      cache_creation_input_tokens:
        response.usage.cache_creation_input_tokens ?? 0,
    },
  };
}
