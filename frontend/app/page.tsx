"use client";
import { motion } from "framer-motion";
import { Button } from "@/components/ui/button";
import { ArrowRight, Activity, ShieldAlert, Cpu } from "lucide-react";
import Link from "next/link";

export default function Home() {
  return (
    <div className="flex flex-col items-center justify-center min-h-[calc(100vh-80px)] overflow-hidden relative">
      <div className="absolute inset-0 bg-[radial-gradient(circle_at_center,rgba(139,92,246,0.15),transparent_50%)]" />
      
      <div className="z-10 max-w-5xl mx-auto px-6 text-center">
        <motion.div
          initial={{ opacity: 0, y: 30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8, ease: [0.23, 1, 0.32, 1] }}
          className="inline-flex items-center gap-2 px-4 py-2 rounded-full border border-white/10 bg-white/5 mb-8 backdrop-blur-md"
        >
          <span className="w-2 h-2 rounded-full bg-primary animate-pulse" />
          <span className="text-sm font-medium tracking-wide">Validator Engine v2.0 Live</span>
        </motion.div>

        <motion.h1
          initial={{ opacity: 0, y: 40 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8, delay: 0.1, ease: [0.23, 1, 0.32, 1] }}
          className="text-6xl md:text-8xl font-bold tracking-tighter text-white mb-6 leading-tight"
        >
          Don't guess. <br />
          <span className="text-transparent bg-clip-text bg-gradient-to-r from-primary to-purple-400">
            Simulate your startup.
          </span>
        </motion.h1>

        <motion.p
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ duration: 0.8, delay: 0.2 }}
          className="text-xl md:text-2xl text-muted max-w-2xl mx-auto mb-12 font-light"
        >
          An AI-native operating system for founders. Detect blind spots, simulate failure scenarios, and stress-test revenue models before writing a single line of code.
        </motion.p>

        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8, delay: 0.3 }}
        >
          <Link href="/auth/register">
            <Button size="lg" className="rounded-full px-8 text-lg font-semibold gap-2 group">
              Start Simulation
              <ArrowRight className="w-5 h-5 group-hover:translate-x-1 transition-transform" />
            </Button>
          </Link>
        </motion.div>
      </div>

      <motion.div 
        initial={{ opacity: 0, y: 100 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 1, delay: 0.5, ease: [0.23, 1, 0.32, 1] }}
        className="mt-24 grid grid-cols-1 md:grid-cols-3 gap-6 max-w-6xl mx-auto px-6"
      >
        {[
          { icon: ShieldAlert, title: "Failure Simulator", desc: "Red-team your idea with realistic 18-month death scenarios." },
          { icon: Activity, title: "Revenue Stress Test", desc: "Deterministic unit economics mixed with AI assumptions." },
          { icon: Cpu, title: "Architecture Gen", desc: "Automated tech stack generation and Mermaid.js diagrams." }
        ].map((feature, i) => (
          <div key={i} className="p-6 rounded-2xl border border-white/5 bg-white/5 backdrop-blur-lg hover:bg-white/10 transition-colors">
            <feature.icon className="w-8 h-8 text-primary mb-4" />
            <h3 className="text-xl font-semibold mb-2">{feature.title}</h3>
            <p className="text-muted">{feature.desc}</p>
          </div>
        ))}
      </motion.div>
    </div>
  );
}
