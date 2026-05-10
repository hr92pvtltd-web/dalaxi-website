import { NextRequest, NextResponse } from "next/server";
import { PDFParse } from "pdf-parse";
import { analyzeContract } from "@/lib/sentinel/analyze";

export const runtime = "nodejs";
export const maxDuration = 180;

const MAX_FILE_BYTES = 10 * 1024 * 1024;
const MAX_TEXT_CHARS = 350_000;

export async function POST(request: NextRequest) {
  let formData: FormData;
  try {
    formData = await request.formData();
  } catch {
    return NextResponse.json(
      { error: "Expected multipart/form-data with a 'file' field." },
      { status: 400 },
    );
  }

  const file = formData.get("file");
  if (!(file instanceof File)) {
    return NextResponse.json(
      { error: "Missing 'file' field. Upload a PDF." },
      { status: 400 },
    );
  }

  if (file.size > MAX_FILE_BYTES) {
    return NextResponse.json(
      {
        error: `File is ${(file.size / 1024 / 1024).toFixed(1)}MB. Maximum is ${MAX_FILE_BYTES / 1024 / 1024}MB.`,
      },
      { status: 413 },
    );
  }

  if (file.size === 0) {
    return NextResponse.json({ error: "File is empty." }, { status: 400 });
  }

  let text: string;
  try {
    const buf = new Uint8Array(await file.arrayBuffer());
    const parser = new PDFParse({ data: buf });
    const result = await parser.getText();
    text = result.text;
    await parser.destroy();
  } catch (err) {
    return NextResponse.json(
      {
        error: `Could not parse PDF: ${(err as Error).message}. Make sure the file is a real PDF (not a scanned image).`,
      },
      { status: 400 },
    );
  }

  if (!text || text.trim().length < 100) {
    return NextResponse.json(
      {
        error:
          "Could not extract enough text from this PDF. It may be a scanned image — Clause Sentinel needs a text-based PDF.",
      },
      { status: 400 },
    );
  }

  if (text.length > MAX_TEXT_CHARS) {
    text = text.slice(0, MAX_TEXT_CHARS);
  }

  try {
    const result = await analyzeContract(text, file.name);
    return NextResponse.json(result);
  } catch (err) {
    const message = (err as Error).message ?? "Unknown error";
    const status = message.includes("ANTHROPIC_API_KEY") ? 503 : 500;
    return NextResponse.json({ error: message }, { status });
  }
}
