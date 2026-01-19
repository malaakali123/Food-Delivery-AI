"use client";
import React from "react";
import { motion } from "framer-motion";
import {
    BarChart3,
    ShieldCheck,
    Target,
    Zap,
    Database,
    Cpu,
    Layers,
    Globe,
    CheckCircle2,
    ArrowLeft,
    ExternalLink
} from "lucide-react";
import Link from "next/link";

const Section = ({ title, icon, children }: { title: string, icon: React.ReactNode, children: React.ReactNode }) => (
    <motion.section
        initial={{ opacity: 0, y: 20 }}
        whileInView={{ opacity: 1, y: 0 }}
        viewport={{ once: true }}
        className="mb-16 bg-white/5 border border-white/10 rounded-3xl p-8 backdrop-blur-xl"
    >
        <div className="flex items-center gap-4 mb-8">
            <div className="w-12 h-12 bg-primary/20 rounded-2xl flex items-center justify-center text-primary">
                {icon}
            </div>
            <h2 className="text-3xl font-bold tracking-tight">{title}</h2>
        </div>
        {children}
    </motion.section>
);

const InfoCard = ({ label, value, description }: { label: string, value: string, description?: string }) => (
    <div className="p-6 bg-white/5 border border-white/10 rounded-2xl hover:border-primary/50 transition-colors">
        <p className="text-white/40 text-sm font-medium uppercase tracking-wider mb-2">{label}</p>
        <h3 className="text-2xl font-bold mb-2">{value}</h3>
        {description && <p className="text-white/60 text-sm leading-relaxed">{description}</p>}
    </div>
);

export default function AnalysisPage() {
    return (
        <div className="min-h-screen bg-[#0d0d0d] text-white font-sans selection:bg-primary/30">
            {/* Background Glows */}
            <div className="fixed inset-0 overflow-hidden pointer-events-none">
                <div className="absolute top-[-10%] left-[-10%] w-[40%] h-[40%] bg-primary/20 blur-[120px] rounded-full" />
                <div className="absolute bottom-[-10%] right-[-10%] w-[40%] h-[40%] bg-blue-500/10 blur-[120px] rounded-full" />
            </div>

            {/* Navigation */}
            <nav className="sticky top-0 z-50 flex justify-between items-center p-6 border-b border-white/10 bg-[#0d0d0d]/80 backdrop-blur-md">
                <Link href="/" className="flex items-center gap-2 group">
                    <ArrowLeft size={20} className="text-white/40 group-hover:text-primary transition-colors" />
                    <span className="text-sm font-medium text-white/60 group-hover:text-white transition-colors">Back to Home</span>
                </Link>
                <div className="flex items-center gap-2">
                    <div className="w-8 h-8 bg-primary rounded-lg flex items-center justify-center">
                        <Zap size={20} fill="white" />
                    </div>
                    <span className="text-xl font-bold tracking-tight">FoodDelivery AI</span>
                </div>
                <div className="w-24" /> {/* Spacer */}
            </nav>

            <main className="max-w-5xl mx-auto px-6 py-20 relative">
                {/* Header */}
                <header className="mb-20 text-center">
                    <motion.div
                        initial={{ opacity: 0, scale: 0.9 }}
                        animate={{ opacity: 1, scale: 1 }}
                        className="inline-block px-4 py-1.5 rounded-full bg-primary/10 border border-primary/20 text-primary text-sm font-bold mb-6"
                    >
                        OFFICIAL PROJECT DOCUMENTATION
                    </motion.div>
                    <motion.h1
                        initial={{ opacity: 0, y: 20 }}
                        animate={{ opacity: 1, y: 0 }}
                        className="text-5xl md:text-7xl font-extrabold mb-8 tracking-tighter"
                    >
                        Project <span className="text-primary italic">Deep-Dive</span> Analysis
                    </motion.h1>
                    <motion.p
                        initial={{ opacity: 0, y: 20 }}
                        animate={{ opacity: 1, y: 0 }}
                        transition={{ delay: 0.1 }}
                        className="text-xl text-white/50 max-w-2xl mx-auto leading-relaxed"
                    >
                        A comprehensive technical report on the architecture, methodology,
                        and machine learning implementation of the Food Delivery Intelligence Platform.
                    </motion.p>
                </header>

                {/* 1. Core Concept */}
                <Section title="The Vision" icon={<Globe />}>
                    <div className="grid grid-cols-1 md:grid-cols-2 gap-12">
                        <div>
                            <h3 className="text-xl font-bold mb-4 text-primary">Project Essence</h3>
                            <p className="text-white/60 leading-relaxed mb-6">
                                This project is an enterprise-level AI solution designed to solve critical challenges
                                in the hyper-competitive food delivery industry. It transforms raw operational data
                                into actionable predictive insights for restaurant owners and platform managers.
                            </p>
                            <ul className="space-y-4">
                                {[
                                    "Real-time Demand Forecasting",
                                    "Fraudulent Review Detection",
                                    "Delivery Pipeline Optimization",
                                    "Customer Retention Intelligence"
                                ].map((item, i) => (
                                    <li key={i} className="flex items-center gap-3 text-white/80">
                                        <CheckCircle2 size={18} className="text-primary" />
                                        {item}
                                    </li>
                                ))}
                            </ul>
                        </div>
                        <div className="space-y-6">
                            <div className="p-6 rounded-2xl bg-white/5 border border-white/10">
                                <h4 className="font-bold mb-2">Why is it necessary?</h4>
                                <p className="text-sm text-white/50 leading-relaxed">
                                    Inefficient delivery routes and unpredictable demand lead to millions in lost revenue.
                                    Our platform mitigates these risks using high-precision ML models.
                                </p>
                            </div>
                            <div className="p-6 rounded-2xl bg-white/5 border border-white/10">
                                <h4 className="font-bold mb-2">What makes it unique?</h4>
                                <p className="text-sm text-white/50 leading-relaxed">
                                    Unlike generic analytics, this platform combines NLP for review authenticity
                                    with complex regression for delivery forecasting, all under one unified dashboard.
                                </p>
                            </div>
                        </div>
                    </div>
                </Section>

                {/* 2. Dataset Details */}
                <Section title="Dataset Intel" icon={<Database />}>
                    <div className="mb-8">
                        <div className="flex flex-wrap gap-4 mb-8">
                            <InfoCard label="Source" value="Zomato Bangalore" description="Kaggle Dataset" />
                            <InfoCard label="Total Records" value="51,000+" description="Raw Data Points" />
                            <InfoCard label="Feature Count" value="17 Columns" description="Rich Metadata" />
                        </div>
                        <div className="p-8 bg-black/40 border border-white/5 rounded-3xl">
                            <h3 className="text-lg font-bold mb-6 flex items-center gap-2">
                                <Layers size={20} className="text-primary" />
                                Key Data Features
                            </h3>
                            <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-6">
                                {[
                                    { name: "Rate", type: "Numerical", desc: "User ratings for restaurants" },
                                    { name: "Votes", type: "Numerical", desc: "Total interaction volume" },
                                    { name: "Approx Cost", type: "Numerical", desc: "Pricing tier baseline" },
                                    { name: "Online Order", type: "Categorical", desc: "Binary status of delivery" },
                                    { name: "Reviews List", type: "Textual", desc: "Unstructured feedback data" },
                                    { name: "Location", type: "Categorical", desc: "Geographic demand distribution" }
                                ].map((feat, i) => (
                                    <div key={i} className="flex flex-col gap-1 p-4 border-l-2 border-primary/20 bg-white/5">
                                        <span className="text-primary font-bold">{feat.name}</span>
                                        <span className="text-[10px] text-white/30 uppercase tracking-widest">{feat.type}</span>
                                        <p className="text-xs text-white/50 mt-2">{feat.desc}</p>
                                    </div>
                                ))}
                            </div>
                        </div>
                    </div>
                    <div className="flex justify-center">
                        <a
                            href="https://www.kaggle.com/datasets/himanshupoddar/zomato-bangalore-restaurants"
                            target="_blank"
                            className="flex items-center gap-2 text-primary hover:underline font-bold"
                        >
                            <ExternalLink size={18} /> View Raw Dataset on Kaggle
                        </a>
                    </div>
                </Section>

                {/* 3. ML Architecture */}
                <Section title="AI Infrastructure" icon={<Cpu />}>
                    <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
                        <div className="bg-gradient-to-br from-primary/10 to-transparent p-8 rounded-3xl border border-primary/20">
                            <div className="flex items-center gap-3 mb-6">
                                <div className="p-2 bg-primary rounded-lg"><BarChart3 size={20} /></div>
                                <h3 className="text-2xl font-bold">Predictive Engines</h3>
                            </div>
                            <div className="space-y-6">
                                <div>
                                    <div className="flex justify-between items-center mb-2">
                                        <span className="font-bold">Order Demand</span>
                                        <span className="text-primary text-sm font-mono">XGBoost Regressor</span>
                                    </div>
                                    <p className="text-sm text-white/50">Predicts future volume based on historical trends.</p>
                                </div>
                                <div>
                                    <div className="flex justify-between items-center mb-2">
                                        <span className="font-bold">Delivery Time</span>
                                        <span className="text-primary text-sm font-mono">Random Forest</span>
                                    </div>
                                    <p className="text-sm text-white/50">Estimates ETA using cost, rating, and location data.</p>
                                </div>
                                <div>
                                    <div className="flex justify-between items-center mb-2">
                                        <span className="font-bold">Churn Prediction</span>
                                        <span className="text-primary text-sm font-mono">XGBoost Classifier</span>
                                    </div>
                                    <p className="text-sm text-white/50">Identifies at-risk restaurants with high accuracy.</p>
                                </div>
                            </div>
                        </div>

                        <div className="bg-gradient-to-br from-blue-500/10 to-transparent p-8 rounded-3xl border border-blue-500/20">
                            <div className="flex items-center gap-3 mb-6">
                                <div className="p-2 bg-blue-500 rounded-lg"><ShieldCheck size={20} /></div>
                                <h3 className="text-2xl font-bold">Analysis Engines</h3>
                            </div>
                            <div className="space-y-6">
                                <div>
                                    <div className="flex justify-between items-center mb-2">
                                        <span className="font-bold">Fraud Detection</span>
                                        <span className="text-blue-400 text-sm font-mono">NLP + Logistic Reg</span>
                                    </div>
                                    <p className="text-sm text-white/50">TF-IDF vectorizer flagging suspicious keyword density.</p>
                                </div>
                                <div>
                                    <div className="flex justify-between items-center mb-2">
                                        <span className="font-bold">Market Segmentation</span>
                                        <span className="text-blue-400 text-sm font-mono">K-Means Cluster</span>
                                    </div>
                                    <p className="text-sm text-white/50">Automated grouping of restaurants into price/performance tiers.</p>
                                </div>
                            </div>
                        </div>
                    </div>
                </Section>

                {/* 4. Technical Stack */}
                <Section title="The Tech Stack" icon={<Zap />}>
                    <div className="grid grid-cols-2 md:grid-cols-4 gap-6">
                        {[
                            { label: "Frontend", value: "Next.js 14", sub: "React & Tailwind" },
                            { label: "Backend", value: "FastAPI", sub: "Python 3.10+" },
                            { label: "ML Ops", value: "Scikit-Learn", sub: "XGBoost & Joblib" },
                            { label: "Design", value: "AEC Glass", sub: "Framer Motion" }
                        ].map((stack, i) => (
                            <div key={i} className="p-6 rounded-2xl bg-white/5 border border-white/10 text-center">
                                <p className="text-[10px] text-white/30 uppercase tracking-[0.2em] mb-4">{stack.label}</p>
                                <h4 className="text-lg font-bold mb-1">{stack.value}</h4>
                                <span className="text-xs text-primary">{stack.sub}</span>
                            </div>
                        ))}
                    </div>
                </Section>

                {/* CTA */}
                <footer className="text-center py-20 border-t border-white/10">
                    <h2 className="text-3xl font-bold mb-8">Ready to see the results?</h2>
                    <div className="flex flex-col sm:flex-row gap-4 justify-center">
                        <a href="http://localhost:8501" target="_blank" rel="noopener noreferrer">
                            <button className="bg-primary hover:scale-105 transition-transform text-white px-10 py-4 rounded-2xl font-bold shadow-lg shadow-primary/20">
                                Launch Live Dashboard
                            </button>
                        </a>
                        <Link href="/">
                            <button className="bg-white/5 hover:bg-white/10 border border-white/10 px-10 py-4 rounded-2xl font-bold transition-all">
                                Back to Homepage
                            </button>
                        </Link>
                    </div>
                    <p className="mt-12 text-white/20 text-sm">
                        Enterprise AI Solutions © 2026 • Full Developer Deployment
                    </p>
                </footer>
            </main>
        </div>
    );
}
