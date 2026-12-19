import React, { useState } from 'react';
import { AnswerVersion } from '../../api/types';
import {
  Copy,
  Check,
  Clock,
  Sparkles,
  CheckCircle2,
  XCircle,
  HelpCircle,
  Layers,
  Wand2,
} from 'lucide-react';

interface AnswerCardProps {
  version: AnswerVersion;
  isStarMethod?: boolean;
  onOpenPersonalize?: () => void;
}

export const AnswerCard: React.FC<AnswerCardProps> = ({
  version,
  isStarMethod = false,
  onOpenPersonalize,
}) => {
  const [copied, setCopied] = useState(false);

  const wordCount = version.sample_response.split(/\s+/).filter(Boolean).length;
  const estimatedSeconds = Math.round((wordCount / 130) * 60);

  const handleCopy = () => {
    navigator.clipboard.writeText(version.sample_response);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  const hasStarBreakdown =
    isStarMethod &&
    (Boolean(version.situation) ||
      Boolean(version.task) ||
      Boolean(version.action) ||
      Boolean(version.result));

  return (
    <div className="bg-white rounded-b-2xl border border-brand-purple-border border-t-0 p-6 md:p-8 space-y-8 shadow-sm">
      {/* Response Action Header */}
      <div className="flex flex-wrap items-center justify-between gap-3 pb-4 border-b border-slate-100">
        <div className="flex items-center gap-4 text-xs text-slate-500">
          <div className="flex items-center gap-1.5">
            <Clock className="w-3.5 h-3.5 text-slate-400" />
            <span>
              ~{estimatedSeconds}s spoken ({wordCount} words)
            </span>
          </div>
          <span className="text-slate-300">•</span>
          <span className="text-emerald-700 font-medium">Natural conversational tone</span>
        </div>

        <div className="flex items-center gap-2">
          {onOpenPersonalize && (
            <button
              onClick={onOpenPersonalize}
              className="inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-xl text-xs font-semibold text-brand-purple bg-brand-purple-light hover:bg-purple-100 border border-brand-purple-border transition-colors"
            >
              <Wand2 className="w-3.5 h-3.5" />
              <span>Tailor to Me</span>
            </button>
          )}

          <button
            onClick={handleCopy}
            className="inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-xl text-xs font-semibold text-slate-700 bg-slate-100 hover:bg-slate-200 transition-colors"
          >
            {copied ? (
              <>
                <Check className="w-3.5 h-3.5 text-emerald-600" />
                <span className="text-emerald-700">Copied to Clipboard</span>
              </>
            ) : (
              <>
                <Copy className="w-3.5 h-3.5 text-slate-500" />
                <span>Copy Response</span>
              </>
            )}
          </button>
        </div>
      </div>

      {/* Main Sample Response */}
      <div>
        <h3 className="text-xs font-bold text-slate-400 uppercase tracking-wider mb-3">
          Verbatim Sample Response
        </h3>
        <div className="bg-slate-50/80 rounded-2xl p-5 md:p-6 border border-slate-200/80 text-slate-800 text-base md:text-lg leading-relaxed whitespace-pre-line font-normal selection:bg-brand-purple-light selection:text-brand-purple">
          "{version.sample_response}"
        </div>
      </div>

      {/* STAR Method Breakdown (if applicable) */}
      {isStarMethod && (
        <div className="rounded-2xl border border-amber-200 bg-amber-50/40 p-5 md:p-6 space-y-4">
          <div className="flex items-center gap-2 text-amber-900 font-bold text-sm">
            <Layers className="w-4 h-4 text-amber-600" />
            <span>The STAR Method</span>
          </div>

          <div className="text-xs sm:text-sm text-slate-700 leading-relaxed bg-white/80 rounded-xl p-4 border border-amber-200/70 space-y-2.5">
            <p className="font-medium text-slate-800">
              Most recruiters recommend structuring your answers using the STAR framework to keep your response clear and focused:
            </p>
            <ol className="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs sm:text-sm">
              <li className="flex items-start gap-2">
                <span className="font-bold text-amber-800 shrink-0">1. S - Situation:</span>
                <span className="text-slate-600">Set the context or background of the event.</span>
              </li>
              <li className="flex items-start gap-2">
                <span className="font-bold text-amber-800 shrink-0">2. T - Task:</span>
                <span className="text-slate-600">Explain your responsibility or the goal you needed to achieve.</span>
              </li>
              <li className="flex items-start gap-2">
                <span className="font-bold text-amber-800 shrink-0">3. A - Action:</span>
                <span className="text-slate-600">Describe the specific, practical steps you took to solve the problem.</span>
              </li>
              <li className="flex items-start gap-2">
                <span className="font-bold text-amber-800 shrink-0">4. R - Result:</span>
                <span className="text-slate-600">Share the positive outcome, data, or lesson learned from your actions.</span>
              </li>
            </ol>
          </div>

          {hasStarBreakdown && (
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-sm pt-2">
              {version.situation && (
                <div className="bg-white p-3.5 rounded-xl border border-amber-100 shadow-2xs">
                  <span className="block text-xs font-bold text-amber-700 uppercase mb-1">
                    S — Situation
                  </span>
                  <p className="text-slate-700 leading-relaxed text-xs sm:text-sm">
                    {version.situation}
                  </p>
                </div>
              )}
              {version.task && (
                <div className="bg-white p-3.5 rounded-xl border border-amber-100 shadow-2xs">
                  <span className="block text-xs font-bold text-amber-700 uppercase mb-1">
                    T — Task
                  </span>
                  <p className="text-slate-700 leading-relaxed text-xs sm:text-sm">
                    {version.task}
                  </p>
                </div>
              )}
              {version.action && (
                <div className="bg-white p-3.5 rounded-xl border border-amber-100 shadow-2xs">
                  <span className="block text-xs font-bold text-amber-700 uppercase mb-1">
                    A — Action Taken
                  </span>
                  <p className="text-slate-700 leading-relaxed text-xs sm:text-sm">
                    {version.action}
                  </p>
                </div>
              )}
              {version.result && (
                <div className="bg-white p-3.5 rounded-xl border border-amber-100 shadow-2xs">
                  <span className="block text-xs font-bold text-amber-700 uppercase mb-1">
                    R — Measurable Result
                  </span>
                  <p className="text-slate-700 leading-relaxed text-xs sm:text-sm">
                    {version.result}
                  </p>
                </div>
              )}
            </div>
          )}
        </div>
      )}

      {/* Key Points & Why it Works Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Key Points */}
        {version.key_points && version.key_points.length > 0 && (
          <div className="bg-white rounded-2xl border border-brand-purple-border p-5 space-y-3">
            <div className="flex items-center gap-2 text-brand-navy font-bold text-sm">
              <CheckCircle2 className="w-4 h-4 text-emerald-600" />
              <span>Key Points to Mention</span>
            </div>
            <ul className="space-y-2 text-sm text-slate-700">
              {version.key_points.map((point, idx) => (
                <li key={idx} className="flex items-start gap-2.5">
                  <span className="w-1.5 h-1.5 rounded-full bg-emerald-500 mt-2 shrink-0" />
                  <span className="leading-snug">{point}</span>
                </li>
              ))}
            </ul>
          </div>
        )}

        {/* Why It Works */}
        {version.why_it_works && (
          <div className="bg-brand-purple-light/40 rounded-2xl border border-brand-purple-border p-5 space-y-3">
            <div className="flex items-center gap-2 text-brand-purple font-bold text-sm">
              <Sparkles className="w-4 h-4 text-brand-purple" />
              <span>Why This Response Works</span>
            </div>
            <p className="text-sm text-slate-700 leading-relaxed">
              {version.why_it_works}
            </p>
          </div>
        )}
      </div>

      {/* Common Mistakes to Avoid */}
      {version.common_mistakes && version.common_mistakes.length > 0 && (
        <div className="bg-rose-50/50 rounded-2xl border border-rose-200 p-5 space-y-3">
          <div className="flex items-center gap-2 text-rose-800 font-bold text-sm">
            <XCircle className="w-4 h-4 text-rose-600" />
            <span>Common Mistakes to Avoid (Red Flags)</span>
          </div>
          <ul className="grid grid-cols-1 md:grid-cols-2 gap-2.5 text-sm text-rose-900">
            {version.common_mistakes.map((mistake, idx) => (
              <li key={idx} className="flex items-start gap-2">
                <span className="text-rose-500 font-bold shrink-0">✕</span>
                <span className="leading-snug">{mistake}</span>
              </li>
            ))}
          </ul>
        </div>
      )}

      {/* Personalization Guidance */}
      {version.personalization_tips && (
        <div className="bg-slate-50 rounded-2xl border border-slate-200 p-5 space-y-2">
          <div className="flex items-center gap-2 text-slate-700 font-bold text-xs uppercase tracking-wider">
            <HelpCircle className="w-3.5 h-3.5 text-slate-400" />
            <span>How to Personalize This Answer</span>
          </div>
          <p className="text-sm text-slate-600 leading-relaxed">
            {version.personalization_tips}
          </p>
        </div>
      )}
    </div>
  );
};
