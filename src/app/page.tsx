import CosmicBackground from "@/components/CosmicBackground";
import Navbar from "@/components/Navbar";
import Hero from "@/components/Hero";
import Stats from "@/components/Stats";
import TrustedBy from "@/components/TrustedBy";
import Services from "@/components/Services";
import WhyDalaxi from "@/components/WhyDalaxi";
import Industries from "@/components/Industries";
import Framework from "@/components/Framework";
import CaseStudy from "@/components/CaseStudy";
import TechPartners from "@/components/TechPartners";
import CTA from "@/components/CTA";
import Footer from "@/components/Footer";

export default function Home() {
  return (
    <>
      <CosmicBackground />
      <Navbar />
      <main className="relative z-10">
        <Hero />
        <Stats />
        <TrustedBy />
        <Services />
        <WhyDalaxi />
        <Industries />
        <Framework />
        <CaseStudy />
        <TechPartners />
        <CTA />
      </main>
      <Footer />
    </>
  );
}
