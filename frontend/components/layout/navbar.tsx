"use client";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { motion } from "framer-motion";
import { BrainCircuit, LogOut, LayoutDashboard } from "lucide-react";
import { useAuthStore } from "@/lib/store";
import { useRouter } from "next/navigation";

export function Navbar() {
  const pathname = usePathname();
  const router = useRouter();
  const { user, logout } = useAuthStore();

  const handleLogout = () => {
    logout();
    router.push("/");
  };

  return (
    <motion.header
      initial={{ y: -100 }}
      animate={{ y: 0 }}
      transition={{ duration: 0.6, ease: [0.22, 1, 0.36, 1] }}
      className="fixed top-0 left-0 right-0 z-50 flex h-20 items-center justify-between px-8 bg-black/50 backdrop-blur-2xl border-b border-white/5"
    >
      <Link href="/" className="flex items-center gap-3 group">
        <div className="w-10 h-10 rounded-xl bg-primary/20 border border-primary/30 flex items-center justify-center group-hover:bg-primary/30 transition-colors">
          <BrainCircuit className="w-5 h-5 text-primary" />
        </div>
        <span className="font-bold text-xl tracking-tighter text-white">Validator.ai</span>
      </Link>

      <div className="flex items-center gap-6">
        {user ? (
          <>
            <Link 
              href="/dashboard" 
              className={`text-sm font-medium transition-colors hover:text-white ${pathname === '/dashboard' ? 'text-white' : 'text-muted'}`}
            >
              Dashboard
            </Link>
            <button 
              onClick={handleLogout}
              className="text-sm font-medium text-muted hover:text-white transition-colors flex items-center gap-2"
            >
              <LogOut className="w-4 h-4" />
              Sign Out
            </button>
          </>
        ) : (
          <>
            <Link href="/auth/login" className="text-sm font-medium text-muted hover:text-white transition-colors">
              Sign In
            </Link>
            <Link 
              href="/auth/register" 
              className="text-sm font-medium bg-white text-black px-5 py-2.5 rounded-full hover:bg-gray-200 transition-colors"
            >
              Get Started
            </Link>
          </>
        )}
      </div>
    </motion.header>
  );
}
