import React, { useState } from 'react';
import { Link, useLocation } from 'react-router-dom';
import { Search, Menu, X, ArrowUpRight, Play } from 'lucide-react';
import { ThemeSelector } from './ThemeSelector';

export const Navbar: React.FC = () => {
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);
  const location = useLocation();

  const isActive = (path: string) => {
    if (path === '/' && location.pathname === '/') return true;
    if (path !== '/' && location.pathname.startsWith(path)) return true;
    return false;
  };

  return (
    <header className="sticky top-0 z-40 bg-white/95 backdrop-blur border-b border-brand-purple-border shadow-xs dark:bg-[#070A12]/95 dark:border-slate-800">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between h-16">
          {/* Brand Logo & HR Tagline */}
          <div className="flex items-center gap-3">
            <Link to="/" className="flex items-center gap-2.5 group">
              <img
                src="/logo.png"
                alt="CodexPetra"
                className="h-10 w-auto object-contain rounded-lg group-hover:scale-105 transition-transform bg-white dark:bg-white/10 p-0.5"
              />
              <div className="flex flex-col">
                <div className="flex items-center gap-1.5">
                  <span className="font-extrabold text-lg tracking-tight text-brand-navy dark:text-white">
                    CodexPetra
                  </span>
                  <span className="px-1.5 py-0.5 text-[10px] font-bold uppercase tracking-wider bg-brand-purple text-white rounded">
                    HR PREP
                  </span>
                </div>
                <span className="text-[11px] text-slate-500 dark:text-slate-400 font-medium hidden sm:inline">
                  Prepare Smart. Speak Confidently.
                </span>
              </div>
            </Link>
          </div>

          {/* Desktop Navigation */}
          <nav className="hidden lg:flex items-center gap-1">
            <Link
              to="/"
              className={`px-3 py-2 rounded-lg text-sm font-medium transition-colors ${
                isActive('/')
                  ? 'text-brand-purple bg-brand-purple-light dark:bg-purple-950/60 font-semibold'
                  : 'text-slate-600 dark:text-slate-300 hover:text-brand-purple hover:bg-slate-50 dark:hover:bg-slate-900'
              }`}
            >
              Questions
            </Link>
            <Link
              to="/companies"
              className={`px-3 py-2 rounded-lg text-sm font-medium transition-colors ${
                isActive('/companies')
                  ? 'text-brand-purple bg-brand-purple-light dark:bg-purple-950/60 font-semibold'
                  : 'text-slate-600 dark:text-slate-300 hover:text-brand-purple hover:bg-slate-50 dark:hover:bg-slate-900'
              }`}
            >
              Companies
            </Link>
            <Link
              to="/roles/sde-backend"
              className={`px-3 py-2 rounded-lg text-sm font-medium transition-colors ${
                isActive('/roles')
                  ? 'text-brand-purple bg-brand-purple-light dark:bg-purple-950/60 font-semibold'
                  : 'text-slate-600 dark:text-slate-300 hover:text-brand-purple hover:bg-slate-50 dark:hover:bg-slate-900'
              }`}
            >
              Roles
            </Link>
            <Link
              to="/academy"
              className={`px-3 py-2 rounded-lg text-sm font-medium transition-colors ${
                isActive('/academy')
                  ? 'text-brand-purple bg-brand-purple-light dark:bg-purple-950/60 font-semibold'
                  : 'text-slate-600 dark:text-slate-300 hover:text-brand-purple hover:bg-slate-50 dark:hover:bg-slate-900'
              }`}
            >
              Academy
            </Link>
            <Link
              to="/mock-interview"
              className={`px-3 py-2 rounded-lg text-sm font-medium transition-colors ${
                isActive('/mock-interview')
                  ? 'text-brand-purple bg-brand-purple-light dark:bg-purple-950/60 font-semibold'
                  : 'text-slate-600 dark:text-slate-300 hover:text-brand-purple hover:bg-slate-50 dark:hover:bg-slate-900'
              }`}
            >
              Mock
            </Link>
            <Link
              to="/dashboard"
              className={`px-3 py-2 rounded-lg text-sm font-medium transition-colors ${
                isActive('/dashboard')
                  ? 'text-brand-purple bg-brand-purple-light dark:bg-purple-950/60 font-semibold'
                  : 'text-slate-600 dark:text-slate-300 hover:text-brand-purple hover:bg-slate-50 dark:hover:bg-slate-900'
              }`}
            >
              Progress
            </Link>
            <Link
              to="/search"
              className={`px-3 py-2 rounded-lg text-sm font-medium transition-colors ${
                isActive('/search')
                  ? 'text-brand-purple bg-brand-purple-light dark:bg-purple-950/60 font-semibold'
                  : 'text-slate-600 dark:text-slate-300 hover:text-brand-purple hover:bg-slate-50 dark:hover:bg-slate-900'
              }`}
            >
              <div className="flex items-center gap-1.5">
                <Search className="w-3.5 h-3.5" />
                <span>Search</span>
              </div>
            </Link>
          </nav>

          {/* Right Toolbar: Appearance Mode, Main Site Link & Start Practice CTA */}
          <div className="hidden md:flex items-center gap-3">
            {/* Appearance Mode Dropdown (Obsidian, Crisp, Warm) */}
            <ThemeSelector />

            <span className="text-slate-300 dark:text-slate-700">|</span>

            <a
              href="https://www.codexpetra.com"
              target="_blank"
              rel="noopener noreferrer"
              className="inline-flex items-center gap-1 px-3 py-1.5 rounded-lg text-xs font-semibold text-slate-600 dark:text-slate-300 hover:text-brand-navy hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors"
            >
              <span>Main Site</span>
              <ArrowUpRight className="w-3.5 h-3.5" />
            </a>

            <Link
              to="/questions/tcs-tell-me-about-yourself"
              className="inline-flex items-center gap-1.5 px-4 py-2 rounded-xl text-xs font-bold text-white bg-brand-purple hover:bg-brand-purple-hover shadow-soft-purple transition-all hover:scale-102"
            >
              <Play className="w-3 h-3 fill-current" />
              <span>Start Practice</span>
            </Link>
          </div>

          {/* Mobile menu button */}
          <div className="md:hidden flex items-center gap-2">
            <ThemeSelector />
            <button
              onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
              className="p-2 rounded-lg text-slate-600 dark:text-slate-300 hover:text-brand-navy hover:bg-slate-100 dark:hover:bg-slate-800"
              aria-label="Toggle menu"
            >
              {mobileMenuOpen ? <X className="w-6 h-6" /> : <Menu className="w-6 h-6" />}
            </button>
          </div>
        </div>
      </div>

      {/* Mobile menu dropdown */}
      {mobileMenuOpen && (
        <div className="md:hidden border-b border-brand-purple-border bg-white dark:bg-[#0B101D] px-4 pt-2 pb-4 space-y-1">
          <Link
            to="/"
            onClick={() => setMobileMenuOpen(false)}
            className="block px-3 py-2 rounded-lg text-base font-medium text-slate-700 dark:text-slate-200 hover:bg-brand-purple-light hover:text-brand-purple"
          >
            All Questions
          </Link>
          <Link
            to="/roles/sde-backend"
            onClick={() => setMobileMenuOpen(false)}
            className="block px-3 py-2 rounded-lg text-base font-medium text-slate-700 dark:text-slate-200 hover:bg-brand-purple-light hover:text-brand-purple"
          >
            Job Roles
          </Link>
          <Link
            to="/companies/tcs"
            onClick={() => setMobileMenuOpen(false)}
            className="block px-3 py-2 rounded-lg text-base font-medium text-slate-700 dark:text-slate-200 hover:bg-brand-purple-light hover:text-brand-purple"
          >
            Hiring Companies
          </Link>
          <Link
            to="/search"
            onClick={() => setMobileMenuOpen(false)}
            className="block px-3 py-2 rounded-lg text-base font-medium text-slate-700 dark:text-slate-200 hover:bg-brand-purple-light hover:text-brand-purple"
          >
            Search Questions
          </Link>
          <div className="pt-2 border-t border-slate-100 dark:border-slate-800 flex items-center justify-between">
            <a
              href="https://www.codexpetra.com"
              target="_blank"
              rel="noopener noreferrer"
              className="flex items-center gap-1 text-sm font-semibold text-slate-600 dark:text-slate-300"
            >
              Visit www.codexpetra.com <ArrowUpRight className="w-3.5 h-3.5" />
            </a>
          </div>
        </div>
      )}
    </header>
  );
};