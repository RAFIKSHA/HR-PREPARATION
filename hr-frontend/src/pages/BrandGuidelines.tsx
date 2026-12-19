import React, { useState } from 'react';
import { SeoMeta } from '../components/seo/SeoMeta';
import {
  Download,
  Copy,
  Check,
  Palette,
  Layout,
  Type,
  Sparkles,
  Layers,
  ArrowRight,
  ShieldCheck,
} from 'lucide-react';

export const BrandGuidelinesPage: React.FC = () => {
  const [copiedColor, setCopiedColor] = useState<string | null>(null);

  const colors = [
    { name: 'Codex Navy (Primary)', hex: '#0F172A', label: 'Slate 900', role: 'Headings, main text, high contrast' },
    { name: 'Codex Navy Deep', hex: '#0B132B', label: 'Dark Navy', role: 'Footer canvas, dark elements' },
    { name: 'Brand Purple Core', hex: '#7C3AED', label: 'Violet 600', role: 'Primary buttons, active tabs, links' },
    { name: 'Brand Purple Hover', hex: '#6D28D9', label: 'Violet 700', role: 'Interactive hover states' },
    { name: 'Soft Purple Border', hex: '#EDE9FE', label: 'Violet 100', role: 'Card outlines, subtle dividers' },
    { name: 'Brand Purple Light', hex: '#F5F3FF', label: 'Violet 50', role: 'Tab highlights, quote backgrounds' },
    { name: 'Nexus Cyan / Blue', hex: '#0066FF', label: 'Electric Blue', role: 'Logo "C" ribbon, technical tabs' },
    { name: 'Nexus Magenta', hex: '#FF007A', label: 'Vibrant Magenta', role: 'Logo "X" lower ribbon, accent pill' },
    { name: 'Nexus Amber', hex: '#FF7A00', label: 'Warm Orange', role: 'Logo "X" upper ribbon, STAR badge' },
    { name: 'Placement Emerald', hex: '#059669', label: 'Emerald 600', role: 'Fresher profile, verified signals' },
  ];

  const handleCopy = (hex: string) => {
    navigator.clipboard.writeText(hex);
    setCopiedColor(hex);
    setTimeout(() => setCopiedColor(null), 2000);
  };

  return (
    <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 py-12 space-y-12">
      <SeoMeta
        title="Brand & Corporate Portal Design Flow"
        description="Official brand identity guidelines, visual design tokens, logo assets, and user journey flow for the CodexPetra HR Interview Preparation Portal."
        canonicalPath="brand"
      />

      {/* Header */}
      <div className="text-center space-y-4 max-w-3xl mx-auto">
        <div className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full text-xs font-bold uppercase tracking-wider bg-brand-purple-light text-brand-purple border border-brand-purple-border">
          <Palette className="w-4 h-4 text-brand-purple" />
          <span>Brand Resources & Design System</span>
        </div>
        <h1 className="text-3xl sm:text-5xl font-extrabold text-brand-navy tracking-tight">
          Brand & Corporate Portal Design Flow
        </h1>
        <p className="text-sm sm:text-base text-slate-600 leading-relaxed">
          The official visual identity, typography system, component tokens, and user experience flow for <strong>hr.codexpetra.com</strong>.
        </p>
      </div>

      {/* 1. Official Logo Identity */}
      <section className="bg-white rounded-3xl border border-brand-purple-border p-6 sm:p-10 shadow-sm space-y-6">
        <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4 pb-6 border-b border-slate-100">
          <div>
            <span className="text-xs font-bold uppercase tracking-wider text-brand-purple">Asset 01</span>
            <h2 className="text-xl sm:text-2xl font-bold text-brand-navy">Official Brand Logo</h2>
            <p className="text-xs text-slate-500 mt-1">
              The "CX" Ribbon Emblem symbolizing technology, growth, and cross-functional convergence.
            </p>
          </div>
          <a
            href="/logo.png"
            download="codexpetra-logo.png"
            className="inline-flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-bold text-white bg-brand-purple hover:bg-brand-purple-hover shadow-soft-purple transition-all"
          >
            <Download className="w-4 h-4" />
            <span>Download PNG Asset</span>
          </a>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-6 items-center">
          {/* Logo Showcase on White */}
          <div className="bg-slate-50 rounded-2xl p-8 border border-slate-200 flex flex-col items-center justify-center text-center space-y-4">
            <img
              src="/logo.png"
              alt="CodexPetra Official Logo"
              className="h-28 sm:h-36 w-auto object-contain rounded-2xl shadow-sm bg-white p-2"
            />
            <span className="text-xs font-semibold text-slate-500">Standard White Background Lockup</span>
          </div>

          {/* Logo Guidelines */}
          <div className="space-y-4 text-xs text-slate-600">
            <div className="bg-white p-4 rounded-xl border border-slate-100 space-y-1">
              <span className="font-bold text-brand-navy block text-sm">Clearspace Rule</span>
              <p>Maintain minimum clear space equal to 20% of the emblem height around the logo.</p>
            </div>
            <div className="bg-white p-4 rounded-xl border border-slate-100 space-y-1">
              <span className="font-bold text-brand-navy block text-sm">Color Hierarchy</span>
              <p>The "C" curve represents continuous learning (Electric Blue); the intersecting "X" represents career milestones (Magenta & Orange).</p>
            </div>
            <div className="bg-white p-4 rounded-xl border border-slate-100 space-y-1">
              <span className="font-bold text-brand-navy block text-sm">Lockup Integrity</span>
              <p>Do not skew, rotate, or alter the color transitions of the CX emblem.</p>
            </div>
          </div>
        </div>
      </section>

      {/* 2. Brand Color Palette */}
      <section className="bg-white rounded-3xl border border-brand-purple-border p-6 sm:p-10 shadow-sm space-y-6">
        <div className="pb-4 border-b border-slate-100">
          <span className="text-xs font-bold uppercase tracking-wider text-brand-purple">Asset 02</span>
          <h2 className="text-xl sm:text-2xl font-bold text-brand-navy">Brand Color Tokens</h2>
          <p className="text-xs text-slate-500 mt-1">Click any color card to copy its HEX value.</p>
        </div>

        <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-5 gap-3.5">
          {colors.map((c) => {
            const isCopied = copiedColor === c.hex;
            return (
              <button
                key={c.hex}
                onClick={() => handleCopy(c.hex)}
                className="group p-3 rounded-2xl border border-slate-200 hover:border-brand-purple hover:shadow-xs transition-all text-left flex flex-col justify-between space-y-3 bg-white"
              >
                <div
                  className="w-full h-14 rounded-xl border border-black/5 shadow-2xs transition-transform group-hover:scale-102 flex items-center justify-center"
                  style={{ backgroundColor: c.hex }}
                >
                  {isCopied && <Check className="w-5 h-5 text-white drop-shadow-md" />}
                </div>
                <div>
                  <div className="flex items-center justify-between">
                    <span className="text-xs font-bold text-brand-navy">{c.hex}</span>
                    <Copy className="w-3 h-3 text-slate-400 group-hover:text-brand-purple" />
                  </div>
                  <span className="block text-[11px] font-semibold text-slate-600 mt-0.5">{c.name}</span>
                  <span className="block text-[10px] text-slate-400 mt-0.5 line-clamp-1">{c.role}</span>
                </div>
              </button>
            );
          })}
        </div>
      </section>

      {/* 3. Corporate Portal Design Flow (User Journey) */}
      <section className="bg-white rounded-3xl border border-brand-purple-border p-6 sm:p-10 shadow-sm space-y-6">
        <div className="pb-4 border-b border-slate-100">
          <span className="text-xs font-bold uppercase tracking-wider text-brand-purple">Framework 03</span>
          <h2 className="text-xl sm:text-2xl font-bold text-brand-navy">Corporate Portal User Journey Flow</h2>
          <p className="text-xs text-slate-500 mt-1">
            How Indian campus graduates and job seekers navigate the preparation funnel.
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
          {[
            {
              step: 'Step 1',
              title: 'Role & Discovery',
              desc: 'Select from 7 tech roles or 6 hiring companies on the homepage.',
              badge: 'Discovery',
            },
            {
              step: 'Step 2',
              title: '6-Tab Profile Match',
              desc: 'Toggle between Fresher, Experienced, Technical, Simple, Professional, Internship.',
              badge: 'Evaluation',
            },
            {
              step: 'Step 3',
              title: '3-Click Personalize',
              desc: 'Instantly substitutes user college, company type, and domain with zero AI.',
              badge: 'Customization',
            },
            {
              step: 'Step 4',
              title: 'One-Click Practice',
              desc: 'Recite with speech time estimates (~45s), copy verbatim, and review STAR breakdown.',
              badge: 'Confidence',
            },
          ].map((item, idx) => (
            <div
              key={idx}
              className="bg-slate-50 p-5 rounded-2xl border border-slate-200/80 flex flex-col justify-between space-y-3"
            >
              <div className="space-y-2">
                <span className="px-2 py-0.5 rounded-full text-[10px] font-bold uppercase tracking-wider bg-brand-purple-light text-brand-purple border border-brand-purple-border">
                  {item.step} • {item.badge}
                </span>
                <h3 className="font-bold text-sm text-brand-navy">{item.title}</h3>
                <p className="text-xs text-slate-600 leading-relaxed">{item.desc}</p>
              </div>
            </div>
          ))}
        </div>
      </section>
    </div>
  );
};
