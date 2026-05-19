"use client";
import { useState, useEffect } from "react";
import { motion } from "framer-motion";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { fetchApi } from "@/lib/api";
import { useRouter } from "next/navigation";
import { useAuthStore } from "@/lib/store";

export default function NewWorkspace() {
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [loading, setLoading] = useState(false);
  const { token } = useAuthStore();
  const router = useRouter();

  useEffect(() => {
    if (!token) {
      router.push("/auth/login");
    }
  }, [token, router]);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    try {
      const res = await fetchApi("/ideas/", {
        method: "POST",
        body: JSON.stringify({ title, description, target_audience: "General" }),
      });
      router.push(`/workspace/${res.id}`);
    } catch (err) {
      alert("Failed to create idea.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-3xl mx-auto px-6 py-20">
      <motion.div 
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="space-y-8"
      >
        <div>
          <h1 className="text-4xl font-bold tracking-tight mb-2">Initialize Simulation</h1>
          <p className="text-muted text-lg">Define your startup hypothesis for the AI engine.</p>
        </div>

        <form onSubmit={handleSubmit} className="space-y-6 bg-card/50 p-8 rounded-3xl border border-white/5 backdrop-blur-xl">
          <div className="space-y-2">
            <label className="text-sm font-medium text-gray-300">Project Name</label>
            <Input 
              placeholder="e.g. Validator.ai" 
              value={title} 
              onChange={(e) => setTitle(e.target.value)} 
              required 
              className="bg-black/80"
            />
          </div>
          
          <div className="space-y-2">
            <label className="text-sm font-medium text-gray-300">Core Hypothesis (Description)</label>
            <textarea
              className="flex min-h-[150px] w-full rounded-xl border border-white/10 bg-black/80 px-4 py-3 text-sm text-white placeholder:text-muted focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-primary focus-visible:border-primary transition-all resize-none"
              placeholder="Describe what it does, who it's for, and how it makes money..."
              value={description}
              onChange={(e) => setDescription(e.target.value)}
              required
            />
          </div>

          <Button type="submit" size="lg" className="w-full" disabled={loading}>
            {loading ? "Engaging AI Engine..." : "Commence Analysis"}
          </Button>
        </form>
      </motion.div>
    </div>
  );
}
