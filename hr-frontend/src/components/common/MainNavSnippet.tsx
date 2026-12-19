import React, { useState } from 'react';
import { Copy, Check, Code } from 'lucide-react';

export const MAIN_NAV_SNIPPET_HTML = `<!-- CodexPetra Main Site (www.codexpetra.com) Navbar Integration -->
<li class="nav-item">
  <a 
    href="https://hr.codexpetra.com" 
    class="nav-link font-semibold text-brand-purple hover:text-brand-purple-dark flex items-center gap-1"
    title="HR Interview Preparation Portal"
  >
    <span>HR Prep</span>
    <span class="badge badge-sm bg-purple-100 text-purple-700 text-xs px-1.5 py-0.5 rounded-full font-bold">New</span>
  </a>
</li>`;

export const MAIN_NAV_SNIPPET_REACT = `// CodexPetra Main Site (React Component Navbar)
import { Sparkles } from 'lucide-react';

export const HrPortalNavLink = () => (
  <a
    href="https://hr.codexpetra.com"
    className="inline-flex items-center gap-1.5 px-3 py-1.5 text-sm font-semibold text-indigo-600 hover:text-indigo-800 transition-colors"
  >
    <span>HR Prep</span>
    <span className="px-1.5 py-0.5 text-[10px] font-bold uppercase tracking-wider bg-indigo-50 text-indigo-700 rounded-full border border-indigo-200">
      Portal
    </span>
  </a>
);`;

export const MainNavSnippetCard: React.FC = () => {
  const [copied, setCopied] = useState(false);

  const handleCopy = () => {
    navigator.clipboard.writeText(MAIN_NAV_SNIPPET_HTML);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  return (
    <div className="bg-white rounded-2xl border border-brand-purple-border p-6 shadow-sm">
      <div className="flex items-center justify-between mb-3">
        <div className="flex items-center gap-2">
          <Code className="w-5 h-5 text-brand-purple" />
          <h3 className="font-bold text-sm text-brand-navy">
            Main Site Navbar Integration Snippet (`www.codexpetra.com`)
          </h3>
        </div>
        <button
          onClick={handleCopy}
          className="inline-flex items-center gap-1.5 px-3 py-1 text-xs font-semibold rounded-lg bg-slate-100 hover:bg-slate-200 text-slate-700 transition-colors"
        >
          {copied ? <Check className="w-3.5 h-3.5 text-emerald-600" /> : <Copy className="w-3.5 h-3.5" />}
          <span>{copied ? 'Copied HTML' : 'Copy Snippet'}</span>
        </button>
      </div>
      <p className="text-xs text-slate-500 mb-3">
        Insert this snippet into the primary navigation bar of <code>www.codexpetra.com</code> to direct job seekers to the HR portal:
      </p>
      <pre className="bg-slate-900 text-slate-100 p-3.5 rounded-xl text-xs overflow-x-auto font-mono">
        {MAIN_NAV_SNIPPET_HTML}
      </pre>
    </div>
  );
};
