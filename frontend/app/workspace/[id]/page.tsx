"use client";
import { useEffect, useState } from "react";
import { useParams, useRouter } from "next/navigation";
import { motion, AnimatePresence } from "framer-motion";
import { fetchApi } from "@/lib/api";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Activity, AlertTriangle, Cpu, DollarSign, BrainCircuit, RefreshCw } from "lucide-react";
import { useAuthStore } from "@/lib/store";

export default function WorkspaceDetail() {
  const params = useParams();
  const ideaId = params.id as string;
  const [report, setReport] = useState<any>(null);
  const [loading, setLoading] = useState(true);
  const [jobStatus, setJobStatus] = useState<string | null>(null);
  const { token } = useAuthStore();
  const router = useRouter();

  useEffect(() => {
    if (!token) {
      router.push("/auth/login");
    }
  }, [token, router]);

  const fetchReport = async () => {
    try {
      const data = await fetchApi(`/ideas/${ideaId}`);
      setReport(data);
      
      // Check if there's a running job
      if (data.jobs && data.jobs.length > 0) {
        const latestJob = data.jobs[data.jobs.length - 1];
        setJobStatus(latestJob.status);
        if (latestJob.status === "RUNNING" || latestJob.status === "PENDING") {
          setTimeout(fetchReport, 3000); // poll every 3s
        }
      } else {
        // No job exists, trigger one
        triggerAnalysis();
      }
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const triggerAnalysis = async () => {
    try {
      await fetchApi(`/ideas/${ideaId}/analyze`, { method: "POST" });
      setJobStatus("PENDING");
      setTimeout(fetchReport, 3000);
    } catch (err) {
      console.error(err);
    }
  };

  useEffect(() => {
    if (ideaId && token) {
      fetchReport();
    }
  }, [ideaId, token]);

  if (loading) {
    return <div className="min-h-[calc(100vh-80px)] flex items-center justify-center text-muted animate-pulse">Initializing Neural Link...</div>;
  }

  const isAnalyzing = jobStatus === "PENDING" || jobStatus === "RUNNING";
  const latestJob = report?.jobs?.length > 0 ? report.jobs[report.jobs.length - 1] : null;
  const displayResults = latestJob ? report?.results?.filter((res: any) => res.job_id === latestJob.id) : [];

  return (
    <div className="max-w-7xl mx-auto px-6 py-12">
      <div className="flex items-center justify-between mb-12">
        <div>
          <h1 className="text-3xl font-bold tracking-tight">{report?.idea?.title || "Simulation"}</h1>
          <p className="text-muted mt-1 max-w-2xl">{report?.idea?.description}</p>
        </div>
        <Button variant="outline" onClick={triggerAnalysis} disabled={isAnalyzing}>
          <RefreshCw className={`w-4 h-4 mr-2 ${isAnalyzing ? "animate-spin" : ""}`} />
          {isAnalyzing ? "Processing..." : "Re-run Engine"}
        </Button>
      </div>

      <AnimatePresence mode="wait">
        {isAnalyzing ? (
          <motion.div 
            key="analyzing"
            initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }}
            className="flex flex-col items-center justify-center py-32 space-y-6"
          >
            <div className="relative">
              <div className="w-24 h-24 rounded-full border-t-2 border-primary animate-spin" />
              <div className="absolute inset-0 flex items-center justify-center">
                <BrainCircuit className="w-8 h-8 text-primary animate-pulse" />
              </div>
            </div>
            <p className="text-xl font-medium tracking-widest uppercase text-primary/80">
              Generating Startup Intelligence...
            </p>
          </motion.div>
        ) : (
          <motion.div 
            key="results"
            initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }}
            className="grid grid-cols-1 md:grid-cols-2 gap-8"
          >
            {displayResults?.map((res: any, idx: number) => (
               <ResultCard key={idx} result={res} />
            ))}
          </motion.div>
        )}
      </AnimatePresence>
    </div>
  );
}

function ResultCard({ result }: { result: any }) {
  const { module_name, result_data } = result;

  if (module_name === "failure_simulator") {
    return (
      <Card className="col-span-1 md:col-span-2">
        <CardHeader>
          <CardTitle className="flex items-center gap-2 text-red-400">
            <AlertTriangle className="w-5 h-5" /> Failure Simulator
          </CardTitle>
          <p className="text-xs text-muted mt-1">AI-predicted scenarios that could kill your startup — with specific triggers and actionable mitigations.</p>
        </CardHeader>
        <CardContent className="grid grid-cols-1 md:grid-cols-3 gap-4">
          {result_data.scenarios?.map((s: any, i: number) => (
            <div key={i} className="p-4 rounded-xl bg-red-950/20 border border-red-500/20 flex flex-col gap-3">
              <div>
                <span className="text-[10px] uppercase font-bold text-red-400/60 tracking-widest block mb-1">Failure Mode #{i + 1}</span>
                <h4 className="font-bold text-white text-sm leading-snug">{s.scenario}</h4>
              </div>
              <div className="text-xs text-red-200/70 bg-red-950/30 px-3 py-2 rounded-lg border border-red-500/10">
                <span className="font-semibold text-red-400 block mb-1">⚡ When does this happen?</span>
                {s.trigger}
              </div>
              <div className="text-xs text-green-400 bg-green-950/30 px-3 py-2 rounded-lg border border-green-500/20">
                <span className="font-semibold block mb-1">✓ How to prevent it:</span>
                {s.mitigation}
              </div>
            </div>
          ))}
        </CardContent>
      </Card>
    );
  }

  if (module_name === "revenue_stress_tester") {
    const ltvCac = result_data.math_analysis?.ltv_to_cac_ratio;
    const isHealthy = ltvCac >= 3;
    return (
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2 text-green-400">
            <DollarSign className="w-5 h-5" /> Unit Economics
          </CardTitle>
          <p className="text-xs text-muted mt-1">Does your business model make mathematical sense? A ratio below 3:1 means you spend more to acquire users than you earn from them.</p>
        </CardHeader>
        <CardContent>
          <div className="flex items-end justify-between mb-2">
            <div>
              <p className="text-xs text-muted mb-1 uppercase font-bold tracking-widest">LTV:CAC Ratio</p>
              <p className={`text-5xl font-black ${isHealthy ? 'text-green-400' : 'text-red-400'}`}>
                {ltvCac}:1
              </p>
            </div>
            <div className={`px-3 py-1 rounded-full text-xs font-bold ${isHealthy ? 'bg-green-500/20 text-green-400' : 'bg-red-500/20 text-red-400'}`}>
              {result_data.math_analysis?.survivability_score}
            </div>
          </div>
          <p className="text-xs text-muted mb-4">{isHealthy ? "✓ For every $1 spent acquiring a user, you earn $" + ltvCac + " back. Industry benchmark is 3:1 minimum." : "⚠ Your business spends more than it earns per customer. This is unsustainable at scale."}</p>
          <div className="space-y-2 text-sm text-gray-400">
            <div className="flex justify-between border-b border-white/5 pb-2">
              <span className="flex flex-col"><span>Est. CAC</span><span className="text-[10px] text-muted/50">Cost to acquire one paying customer</span></span>
              <span className="text-white font-semibold">${result_data.ai_assumptions?.estimated_cac_usd}</span>
            </div>
            <div className="flex justify-between border-b border-white/5 pb-2">
              <span className="flex flex-col"><span>Est. LTV</span><span className="text-[10px] text-muted/50">Total revenue from one customer before they leave</span></span>
              <span className="text-white font-semibold">${result_data.ai_assumptions?.estimated_ltv_usd}</span>
            </div>
            <div className="flex justify-between">
              <span className="flex flex-col"><span>Monthly Churn</span><span className="text-[10px] text-muted/50">% of paying customers who cancel each month</span></span>
              <span className="text-white font-semibold">{result_data.ai_assumptions?.monthly_churn_rate_percentage}%</span>
            </div>
          </div>
        </CardContent>
      </Card>
    );
  }

  if (module_name === "architecture_generator") {
    return (
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2 text-blue-400">
            <Cpu className="w-5 h-5" /> MVP Architecture
          </CardTitle>
          <p className="text-xs text-muted mt-1">Your recommended technology stack to build and ship this product. Each layer is chosen for production-readiness and scalability.</p>
        </CardHeader>
        <CardContent>
          <div className="space-y-4">
            <div className="grid grid-cols-2 gap-4">
              <div className="p-3 bg-blue-950/20 border border-blue-500/20 rounded-lg">
                <span className="text-[10px] text-blue-400/70 uppercase font-bold block mb-1">Frontend</span>
                <span className="text-xs text-blue-200/50 block mb-2">What the user sees and interacts with</span>
                <span className="text-sm text-white font-medium">{result_data.frontend_stack}</span>
              </div>
              <div className="p-3 bg-blue-950/20 border border-blue-500/20 rounded-lg">
                <span className="text-[10px] text-blue-400/70 uppercase font-bold block mb-1">Backend</span>
                <span className="text-xs text-blue-200/50 block mb-2">Server logic, APIs, and business rules</span>
                <span className="text-sm text-white font-medium">{result_data.backend_stack}</span>
              </div>
              <div className="p-3 bg-blue-950/20 border border-blue-500/20 rounded-lg">
                <span className="text-[10px] text-blue-400/70 uppercase font-bold block mb-1">Database</span>
                <span className="text-xs text-blue-200/50 block mb-2">Where all your data is stored and cached</span>
                <span className="text-sm text-white font-medium">{result_data.database}</span>
              </div>
              <div className="p-3 bg-blue-950/20 border border-blue-500/20 rounded-lg">
                <span className="text-[10px] text-blue-400/70 uppercase font-bold block mb-1">Infrastructure</span>
                <span className="text-xs text-blue-200/50 block mb-2">Cloud providers to host and deploy your app</span>
                <span className="text-sm text-white font-medium">{result_data.infrastructure}</span>
              </div>
            </div>
          </div>
        </CardContent>
      </Card>
    );
  }

  if (module_name === "contradiction_engine") {
    return (
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2 text-purple-400">
            <Activity className="w-5 h-5" /> Market Contradictions
          </CardTitle>
          <p className="text-xs text-muted mt-1">Hidden friction points where the people involved in your product have fundamentally conflicting goals — these are the silent killers of B2B products.</p>
        </CardHeader>
        <CardContent className="space-y-4">
          <div className="space-y-3">
            <p className="text-[10px] uppercase font-bold text-muted tracking-widest">Who is involved in your market?</p>
            {result_data.stakeholders?.map((s: string, i: number) => (
              <div key={i} className="bg-purple-950/20 border border-purple-500/20 p-3 rounded-xl">
                <span className="text-xs font-bold text-purple-300 block mb-1">Stakeholder {i + 1}: {s}</span>
                {result_data.incentives?.[i] && (
                  <span className="text-xs text-purple-200/60">↳ True motivation: {result_data.incentives[i]}</span>
                )}
              </div>
            ))}
          </div>
          <div className="bg-red-950/20 border border-red-500/20 p-4 rounded-xl">
            <span className="text-xs text-red-400 font-bold uppercase mb-2 block">⚡ Where these goals collide (your real product challenge):</span>
            <ul className="space-y-2">
              {result_data.contradictions?.map((c: string, i: number) => (
                <li key={i} className="text-sm text-red-200/80 flex gap-2">
                  <span className="text-red-400 mt-0.5 shrink-0">→</span>
                  <span>{c}</span>
                </li>
              ))}
            </ul>
          </div>
        </CardContent>
      </Card>
    );
  }

  if (module_name === "complexity_estimator") {
    return (
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2 text-orange-400">
            <Cpu className="w-5 h-5" /> Execution Complexity
          </CardTitle>
          <p className="text-xs text-muted mt-1">How hard is this product to actually build? Each "Epic" is a major engineering feature, scored 1–10. Higher = harder. This tells you where your MVP will get stuck.</p>
        </CardHeader>
        <CardContent>
          <div className="flex justify-between items-end mb-4">
            <div>
              <p className="text-xs text-muted mb-1 uppercase font-bold tracking-widest">Total Build Score</p>
              <p className="text-5xl font-black text-orange-400">{result_data.total_score}</p>
              <p className="text-xs text-muted mt-1">{result_data.total_score < 20 ? "Simple MVP — 1-2 engineers, 3 months" : result_data.total_score < 35 ? "Medium complexity — 3-4 engineers, 6 months" : "High complexity — full team, 12+ months"}</p>
            </div>
            <div className="text-right">
              <p className="text-xs text-muted mb-1 uppercase font-bold tracking-widest">Hardest to Build</p>
              <span className="px-3 py-1 bg-orange-500/20 border border-orange-500/30 text-orange-300 rounded-full text-xs font-bold">
                {result_data.technical_bottleneck}
              </span>
              <p className="text-[10px] text-muted mt-1">This will delay your timeline the most</p>
            </div>
          </div>
          <div className="space-y-2 mt-4">
            <p className="text-[10px] font-bold text-muted uppercase tracking-widest mb-3">Required Engineering Epics (Major Features)</p>
            {result_data.epics?.map((epic: any, i: number) => (
              <div key={i} className="flex justify-between items-center p-3 bg-black/50 border border-white/5 rounded-lg gap-3">
                <div className="flex-1">
                  <h4 className="text-sm font-semibold text-white">{epic.name}</h4>
                  <p className="text-xs text-muted">{epic.description}</p>
                </div>
                <div className="flex flex-col items-center shrink-0">
                  <div className={`flex items-center justify-center w-9 h-9 rounded-full text-xs font-black border ${
                    epic.complexity_score >= 8 ? 'bg-red-500/10 border-red-500/30 text-red-300' :
                    epic.complexity_score >= 6 ? 'bg-orange-500/10 border-orange-500/30 text-orange-300' :
                    'bg-green-500/10 border-green-500/30 text-green-300'
                  }`}>
                    {epic.complexity_score}
                  </div>
                  <span className="text-[9px] text-muted mt-0.5">/10</span>
                </div>
              </div>
            ))}
          </div>
        </CardContent>
      </Card>
    );
  }

  // Fallback for others
  return (
    <Card>
      <CardHeader>
        <CardTitle className="flex items-center gap-2 text-primary">
          <Activity className="w-5 h-5" /> {module_name.replace("_", " ").toUpperCase()}
        </CardTitle>
      </CardHeader>
      <CardContent>
        <pre className="text-xs text-muted overflow-auto max-h-48 p-4 bg-black/50 rounded-lg border border-white/5">
          {JSON.stringify(result_data, null, 2)}
        </pre>
      </CardContent>
    </Card>
  );
}
