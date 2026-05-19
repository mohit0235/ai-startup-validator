"use client";
import { useEffect, useState } from "react";
import { fetchApi } from "@/lib/api";
import { Button } from "@/components/ui/button";
import { Card } from "@/components/ui/card";
import { Plus, Clock, ArrowRight, BrainCircuit } from "lucide-react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { useAuthStore } from "@/lib/store";
import { motion } from "framer-motion";

interface Idea {
  id: string;
  title: string;
  description: string;
  target_audience: string | null;
  created_at: string;
}

export default function Dashboard() {
  const { token } = useAuthStore();
  const router = useRouter();
  const [ideas, setIdeas] = useState<Idea[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    if (!token) {
      router.push("/auth/login");
      return;
    }
    fetchApi("/ideas/")
      .then((data) => setIdeas(data))
      .catch(console.error)
      .finally(() => setLoading(false));
  }, [token, router]);

  return (
    <div className="max-w-7xl mx-auto px-6 py-12">
      <div className="flex items-center justify-between mb-12">
        <div>
          <h1 className="text-4xl font-bold tracking-tight mb-2">Command Center</h1>
          <p className="text-muted">Your saved startup simulations.</p>
        </div>
        <Link href="/workspace">
          <Button className="gap-2">
            <Plus className="w-5 h-5" /> New Simulation
          </Button>
        </Link>
      </div>

      {loading ? (
        <div className="text-muted animate-pulse text-center py-24">Loading simulations...</div>
      ) : ideas.length === 0 ? (
        <Card className="border-dashed border-white/20 bg-transparent flex flex-col items-center justify-center p-12 text-center">
          <Clock className="w-12 h-12 text-muted mb-4 opacity-50" />
          <h3 className="text-lg font-semibold mb-2">No Simulations Yet</h3>
          <p className="text-sm text-muted mb-6">Start your first startup analysis.</p>
          <Link href="/workspace">
            <Button variant="secondary" size="sm">Create Workspace</Button>
          </Link>
        </Card>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {ideas.map((idea, i) => (
            <motion.div
              key={idea.id}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: i * 0.07 }}
            >
              <Link href={`/workspace/${idea.id}`}>
                <Card className="group p-6 cursor-pointer hover:border-primary/50 transition-all duration-300 hover:shadow-lg hover:shadow-primary/5 h-full flex flex-col justify-between">
                  <div>
                    <div className="flex items-center gap-2 mb-3">
                      <BrainCircuit className="w-4 h-4 text-primary" />
                      <span className="text-xs text-primary font-semibold uppercase tracking-widest">Simulation</span>
                    </div>
                    <h3 className="text-lg font-bold text-white mb-2 line-clamp-1 group-hover:text-primary transition-colors">
                      {idea.title}
                    </h3>
                    <p className="text-sm text-muted line-clamp-2">{idea.description}</p>
                  </div>
                  <div className="flex items-center justify-between mt-6 pt-4 border-t border-white/5">
                    <span className="text-xs text-muted">
                      {new Date(idea.created_at).toLocaleDateString("en-US", { month: "short", day: "numeric", year: "numeric" })}
                    </span>
                    <ArrowRight className="w-4 h-4 text-muted group-hover:text-primary group-hover:translate-x-1 transition-all" />
                  </div>
                </Card>
              </Link>
            </motion.div>
          ))}

          {/* Always show "New Simulation" card at the end */}
          <Link href="/workspace">
            <Card className="p-6 cursor-pointer border-dashed border-white/20 bg-transparent flex flex-col items-center justify-center min-h-[180px] hover:border-primary/40 hover:bg-primary/5 transition-all duration-300 group">
              <Plus className="w-8 h-8 text-muted group-hover:text-primary transition-colors mb-2" />
              <span className="text-sm text-muted group-hover:text-primary transition-colors font-medium">New Simulation</span>
            </Card>
          </Link>
        </div>
      )}
    </div>
  );
}
