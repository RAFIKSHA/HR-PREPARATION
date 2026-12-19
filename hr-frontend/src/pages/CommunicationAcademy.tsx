import React from 'react';
import { Link } from 'react-router-dom';
import {
  MessageSquareQuote,
  CheckCircle2,
  XCircle,
  Sparkles,
  Mic,
  ShieldCheck,
  ArrowRight,
  Layers,
} from 'lucide-react';
import { SeoMeta } from '../components/seo/SeoMeta';

const FRAMEWORKS = [
  {
    name: 'STAR (Behavioral Stories)',
    steps: 'Situation (1 line) → Task (your job) → Action (what YOU did) → Result (outcome + lesson)',
    rule: 'Keep it under 90 seconds. Use "I" for your own actions, "we" for team wins.',
  },
  {
    name: 'PPF (Tell Me About Yourself)',
    steps: 'Present (who you are + 1 skill) → Past (1 real project) → Future (why this role/company)',
    rule: 'Finish in 45–60 seconds. Never read your resume line by line.',
  },
  {
    name: 'PREP (Opinion / HR Questions)',
    steps: 'Point (direct answer) → Reason (why) → Example (1 short proof) → Point (restate cleanly)',
    rule: 'Great for "Why should we hire you?" or "Are you flexible?"',
  },
  {
    name: 'CDC (Critical Thinking)',
    steps: 'Clarify facts first → Decide using impact & deadline → Communicate early with lead/client',
    rule: 'Never act alone on big risks or silently miss a deadline.',
  },
  {
    name: 'Think Aloud (Puzzles & Coding)',
    steps: 'Restate the problem → State assumptions → Solve step by step → Check edge cases',
    rule: 'Interviewers score your structured thinking even before the final number.',
  },
];

const WEAK_VS_IMPROVED = [
  {
    topic: 'Tell Me About Yourself',
    weak: '"I am a hardworking, self-motivated individual from a good family. I scored 88% in 10th, 90% in 12th, and I am a quick learner seeking a challenging role in a reputed MNC."',
    improved: '"I am a final-year CSE student from Chennai. Last semester I built a college event portal in Java and MySQL for 500 students. I want to start at TCS to learn on real client projects."',
    why: 'Drops generic adjectives and school marks; gives 1 real project + clear company goal in 3 short sentences.',
  },
  {
    topic: 'What Is Your Weakness?',
    weak: '"I am a perfectionist and I work too hard until the job is 100% done."',
    improved: '"I used to spend too long polishing code before asking for feedback. Now I set a 30-minute timer—if I am still stuck, I ask a teammate. It saves me hours."',
    why: 'Shows a genuine, non-fatal habit and a concrete rule already fixing it.',
  },
  {
    topic: 'When You Do Not Know an Answer',
    weak: '(Guesses randomly or stays silent for 20 seconds looking panicked)',
    improved: '"I am not sure about the exact syntax right now, but here is how I think it works conceptually, and I would verify it in the official docs."',
    why: 'Honesty + calm structured thinking builds far more trust than bluffing.',
  },
];

export const CommunicationAcademyPage: React.FC = () => {
  return (
    <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 py-10 space-y-10 animate-fade-in">
      <SeoMeta
        title="Communication Academy — How to Speak with Confidence"
        description="Learn how to start answers, use STAR & PREP, avoid filler words, handle unknown questions, and speak naturally in interviews."
        canonicalPath="academy"
      />

      <section className="rounded-3xl border border-brand-purple-border bg-gradient-to-r from-purple-50 via-white to-indigo-50 p-8 space-y-4">
        <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full text-xs font-bold bg-brand-purple-light text-brand-purple border border-brand-purple-border">
          <MessageSquareQuote className="w-3.5 h-3.5" />
          <span>Communication Academy</span>
        </div>
        <h1 className="text-3xl sm:text-4xl font-extrabold text-brand-navy">
          Speak Clearly. <span className="text-cx-hero-gradient">Never Sound Memorized.</span>
        </h1>
        <p className="text-sm text-slate-600 max-w-2xl">
          Good interview English is not complicated English. It is short sentences, real examples, steady pacing, and honest answers.
        </p>
      </section>

      {/* 8 Practical Speaking Rules */}
      <section className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        {[
          { title: '1. How to Start', text: 'Answer the direct question in your very first sentence before giving background.' },
          { title: '2. Pace & Pauses', text: 'Speak at ~125 words/min. Pause 1 second instead of saying "um", "like", or "actually".' },
          { title: '3. Use Keywords', text: 'Drop 2–3 natural keywords (e.g., ownership, test case, deadline) without forcing jargon.' },
          { title: '4. Close Cleanly', text: 'End on the result or lesson learned—do not trail off with "so yeah, that is it."' },
        ].map((rule, i) => (
          <div key={i} className="bg-white rounded-2xl border border-brand-purple-border p-5 space-y-2 shadow-2xs">
            <h3 className="font-extrabold text-sm text-brand-navy">{rule.title}</h3>
            <p className="text-xs text-slate-600 leading-relaxed">{rule.text}</p>
          </div>
        ))}
      </section>

      {/* Frameworks */}
      <section className="space-y-4">
        <div className="flex items-center gap-2">
          <Layers className="w-5 h-5 text-brand-purple" />
          <h2 className="text-xl font-extrabold text-brand-navy">5 Proven Answer Frameworks</h2>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {FRAMEWORKS.map((fw, idx) => (
            <div key={idx} className="bg-white rounded-2xl border border-slate-200 p-5 space-y-2">
              <h3 className="font-bold text-sm text-brand-purple">{fw.name}</h3>
              <p className="text-xs font-semibold text-slate-800">{fw.steps}</p>
              <p className="text-xs text-slate-500">{fw.rule}</p>
            </div>
          ))}
        </div>
      </section>

      {/* Weak vs Improved */}
      <section className="space-y-4">
        <div className="flex items-center gap-2">
          <Sparkles className="w-5 h-5 text-brand-purple" />
          <h2 className="text-xl font-extrabold text-brand-navy">Weak Answer vs. Improved Answer</h2>
        </div>
        <div className="space-y-4">
          {WEAK_VS_IMPROVED.map((item, idx) => (
            <div key={idx} className="bg-white rounded-3xl border border-slate-200 p-6 space-y-4">
              <h3 className="font-extrabold text-base text-brand-navy">{item.topic}</h3>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div className="p-4 rounded-2xl bg-rose-50/70 border border-rose-200 space-y-1.5">
                  <div className="flex items-center gap-1.5 text-rose-800 font-bold text-xs">
                    <XCircle className="w-4 h-4" />
                    <span>Weak (Avoid)</span>
                  </div>
                  <p className="text-xs text-rose-900 leading-relaxed">{item.weak}</p>
                </div>
                <div className="p-4 rounded-2xl bg-emerald-50/70 border border-emerald-200 space-y-1.5">
                  <div className="flex items-center gap-1.5 text-emerald-800 font-bold text-xs">
                    <CheckCircle2 className="w-4 h-4" />
                    <span>Improved (Speak Like This)</span>
                  </div>
                  <p className="text-xs text-emerald-900 leading-relaxed">{item.improved}</p>
                </div>
              </div>
              <p className="text-xs text-slate-600">
                <strong className="text-brand-navy">Why it works:</strong> {item.why}
              </p>
            </div>
          ))}
        </div>
      </section>

      <div className="rounded-3xl bg-gradient-to-r from-[#2A0E61] to-[#6D28D9] p-8 text-white flex flex-col sm:flex-row items-center justify-between gap-4">
        <div className="space-y-1">
          <h3 className="text-lg font-extrabold flex items-center gap-2">
            <Mic className="w-5 h-5" />
            <span>Ready to test yourself under a timer?</span>
          </h3>
          <p className="text-xs text-purple-200">Launch a randomized Mock Interview or Timed Aptitude Challenge.</p>
        </div>
        <Link
          to="/mock-interview"
          className="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl text-xs font-bold bg-white text-brand-navy hover:bg-slate-100 shrink-0"
        >
          <span>Start Mock Interview</span>
          <ArrowRight className="w-4 h-4" />
        </Link>
      </div>
    </div>
  );
};
