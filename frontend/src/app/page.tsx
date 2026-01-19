"use client";
import React from "react";
import { motion } from "framer-motion";
import { ArrowRight, BarChart3, ShieldCheck, Target, Zap, FileSearch } from "lucide-react";
import Link from "next/link";

export default function LandingPage() {
    return (
        <div className="min-h-screen bg-[#0d0d0d] text-white font-sans">
            {/* Navigation */}
            <nav className="flex justify-between items-center p-6 border-b border-white/10">
                <div className="flex items-center gap-2">
                    <div className="w-8 h-8 bg-primary rounded-lg flex items-center justify-center">
                        <Zap size={20} fill="white" />
                    </div>
                    <span className="text-xl font-bold tracking-tight">FoodDelivery AI</span>
                </div>
                <div className="flex gap-8 text-sm font-medium text-white/60">
                    <a href="#" className="hover:text-primary transition-colors">Solutions</a>
                    <Link href="/analysis" className="hover:text-primary transition-colors">Project Analysis</Link>
                    <a href="#" className="hover:text-primary transition-colors">Pricing</a>
                </div>
                <a href="http://localhost:8501" target="_blank" rel="noopener noreferrer">
                    <button className="bg-primary hover:bg-primary/90 text-white px-5 py-2 rounded-full font-bold transition-all">
                        Launch Dashboard
                    </button>
                </a>
            </nav>

            {/* Hero Section */}
            <section className="max-w-7xl mx-auto px-6 pt-24 pb-32 flex flex-col items-center text-center">
                <motion.div
                    initial={{ opacity: 0, y: 20 }}
                    animate={{ opacity: 1, y: 0 }}
                    className="inline-flex items-center gap-2 bg-white/5 border border-white/10 px-4 py-2 rounded-full text-sm text-primary font-semibold mb-8"
                >
                    <span className="w-2 h-2 bg-primary rounded-full animate-pulse" />
                    Now with Real-time Demand Forecasting
                </motion.div>

                <motion.h1
                    initial={{ opacity: 0, y: 20 }}
                    animate={{ opacity: 1, y: 0 }}
                    transition={{ delay: 0.1 }}
                    className="text-6xl md:text-8xl font-extrabold mb-8 tracking-tighter"
                >
                    The Future of <span className="text-primary">Delivery</span> <br />
                    Intelligence.
                </motion.h1>

                <motion.p
                    initial={{ opacity: 0, y: 20 }}
                    animate={{ opacity: 1, y: 0 }}
                    transition={{ delay: 0.2 }}
                    className="text-xl text-white/50 max-w-2xl mb-12"
                >
                    An enterprise-grade platform for restaurants to predict demand,
                    optimize delivery times, and detect fraudulent reviews using
                    state-of-the-art Machine Learning.
                </motion.p>

                <motion.div
                    initial={{ opacity: 0, y: 20 }}
                    animate={{ opacity: 1, y: 0 }}
                    transition={{ delay: 0.3 }}
                    className="flex gap-4"
                >
                    <Link href="/analysis">
                        <button className="bg-primary hover:scale-105 transition-transform text-white px-8 py-4 rounded-xl font-bold text-lg flex items-center gap-2">
                            Project Analysis <FileSearch size={20} />
                        </button>
                    </Link>
                    <a href="http://localhost:8501" target="_blank" rel="noopener noreferrer">
                        <button className="bg-white/5 hover:bg-white/10 border border-white/10 px-8 py-4 rounded-xl font-bold text-lg transition-all">
                            View Live Demo
                        </button>
                    </a>
                </motion.div>
            </section>

            {/* Features Grid */}
            <section className="bg-white/5 py-24">
                <div className="max-w-7xl mx-auto px-6 grid grid-cols-1 md:grid-cols-3 gap-8">
                    {[
                        {
                            icon: <BarChart3 className="text-primary" />,
                            title: "Demand Prediction",
                            desc: "XGBoost-powered forecasting with 92% historical accuracy for order volumes."
                        },
                        {
                            icon: <ShieldCheck className="text-primary" />,
                            title: "Fraud Detection",
                            desc: "Advanced NLP pipelines to automatically flag suspicious rating and review patterns."
                        },
                        {
                            icon: <Target className="text-primary" />,
                            title: "Churn Analysis",
                            desc: "Early warning system to identify and retain at-risk delivery partners."
                        }
                    ].map((f, i) => (
                        <div key={i} className="bg-[#0d0d0d] p-8 rounded-3xl border border-white/10 hover:border-primary/50 transition-colors">
                            <div className="mb-6">{f.icon}</div>
                            <h3 className="text-2xl font-bold mb-4">{f.title}</h3>
                            <p className="text-white/40 leading-relaxed">{f.desc}</p>
                        </div>
                    ))}
                </div>
            </section>
        </div>
    );
}
