import React from 'react';
import { Link } from 'react-router-dom';
import { ShieldCheck, Heart } from 'lucide-react';

export const Footer: React.FC = () => {
  return (
    <footer className="bg-white border-t border-brand-purple-border mt-auto">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-8 mb-8">
          {/* Brand & Mission */}
          <div className="md:col-span-2 space-y-3">
            <div className="flex items-center gap-2.5">
              <img
                src="/logo.png"
                alt="CodexPetra"
                className="h-8 w-auto object-contain rounded-md"
              />
              <span className="font-extrabold text-lg text-brand-navy">
                CodexPetra HR Portal
              </span>
            </div>
            <p className="text-sm text-slate-600 max-w-md leading-relaxed">
              <strong>"Prepare Smart. Speak Confidently. Get Hired."</strong>
              <br />
              Tailored for Indian college students, freshers, and professionals. Every interview question features 6 authentic answer profiles: Fresher, Experienced, Technical, Simple English, Professional, and Internship.
            </p>
            <div className="flex flex-wrap items-center gap-3 text-xs text-slate-500 pt-1">
              <span className="inline-flex items-center gap-1.5">
                <ShieldCheck className="w-4 h-4 text-emerald-600" />
                <span>100% Free • No Login Required • DPDP Act Compliant</span>
              </span>
              <Link to="/privacy" className="text-brand-purple font-bold hover:underline">
                Privacy & DPDP Rights
              </Link>
            </div>
          </div>

          {/* Quick Categories */}
          <div>
            <h4 className="text-xs font-bold text-brand-navy uppercase tracking-wider mb-3">
              Core Categories
            </h4>
            <ul className="space-y-2 text-sm text-slate-600">
              <li>
                <Link to="/?category=introductions" className="hover:text-brand-purple transition-colors">
                  Introductions & Background
                </Link>
              </li>
              <li>
                <Link to="/?category=behavioral-teamwork" className="hover:text-brand-purple transition-colors">
                  Behavioral & Teamwork
                </Link>
              </li>
              <li>
                <Link to="/?category=conflict-failure" className="hover:text-brand-purple transition-colors">
                  Conflict & Failure (STAR)
                </Link>
              </li>
              <li>
                <Link to="/?category=career-goals-fit" className="hover:text-brand-purple transition-colors">
                  Career Goals & Culture Fit
                </Link>
              </li>
              <li>
                <Link to="/?category=work-ethic-relocation" className="hover:text-brand-purple transition-colors">
                  Shifts & Relocation
                </Link>
              </li>
            </ul>
          </div>

          {/* Top Companies */}
          <div>
            <h4 className="text-xs font-bold text-brand-navy uppercase tracking-wider mb-3">
              Top Hiring Companies
            </h4>
            <ul className="space-y-2 text-sm text-slate-600">
              <li>
                <Link to="/companies/tcs" className="hover:text-brand-purple transition-colors">
                  TCS Interview Prep
                </Link>
              </li>
              <li>
                <Link to="/companies/infosys" className="hover:text-brand-purple transition-colors">
                  Infosys Interview Prep
                </Link>
              </li>
              <li>
                <Link to="/companies/wipro" className="hover:text-brand-purple transition-colors">
                  Wipro Interview Prep
                </Link>
              </li>
              <li>
                <Link to="/companies/amazon-india" className="hover:text-brand-purple transition-colors">
                  Amazon India Leadership
                </Link>
              </li>
              <li>
                <Link to="/companies/zoho" className="hover:text-brand-purple transition-colors">
                  Zoho Core Culture
                </Link>
              </li>
            </ul>
          </div>
        </div>

        {/* Disclaimer & Copyright */}
        <div className="pt-8 border-t border-slate-100 flex flex-col sm:flex-row items-center justify-between gap-4 text-xs text-slate-500">
          <p>
            © {new Date().getFullYear()} CodexPetra (
            <a href="https://www.codexpetra.com" className="hover:text-brand-purple underline">
              www.codexpetra.com
            </a>
            ). All rights reserved.
          </p>
          <p className="text-center sm:text-right text-[11px] max-w-xl text-slate-400">
            Disclaimer: Questions labeled "Reported by candidates" are submitted by interviewees for preparation purposes and are not endorsed or verified by the respective companies.
          </p>
        </div>
      </div>
    </footer>
  );
};
