import React, { useState, useRef, useEffect } from 'react';
import { useTheme, ThemeMode } from '../../context/ThemeContext';
import { Moon, Sun, BookOpen, Check, Sparkles, ChevronDown } from 'lucide-react';

interface ThemeOption {
  id: ThemeMode;
  name: string;
  tagline: string;
  icon: React.ComponentType<{ className?: string }>;
  iconBg: string;
  iconColor: string;
}

const THEME_OPTIONS: ThemeOption[] = [
  {
    id: 'obsidian',
    name: 'Obsidian Black',
    tagline: 'AMOLED Jet Black & Neon Focus',
    icon: Moon,
    iconBg: 'bg-purple-950/80 border border-purple-800/50',
    iconColor: 'text-purple-300',
  },
  {
    id: 'crisp',
    name: 'Crisp White',
    tagline: 'Clean Slate & Pure High Contrast',
    icon: Sun,
    iconBg: 'bg-amber-100/70 border border-amber-200/80',
    iconColor: 'text-amber-600',
  },
  {
    id: 'warm',
    name: 'Warm Study Mode',
    tagline: 'Parchment Sepia & Eye-Care Calm',
    icon: BookOpen,
    iconBg: 'bg-amber-100/90 border border-amber-300/80',
    iconColor: 'text-amber-800',
  },
];

export const ThemeSelector: React.FC = () => {
  const { theme, setTheme } = useTheme();
  const [open, setOpen] = useState(false);
  const containerRef = useRef<HTMLDivElement>(null);

  // Close dropdown when clicking outside
  useEffect(() => {
    function handleClickOutside(event: MouseEvent) {
      if (containerRef.current && !containerRef.current.contains(event.target as Node)) {
        setOpen(false);
      }
    }
    document.addEventListener('mousedown', handleClickOutside);
    return () => document.removeEventListener('mousedown', handleClickOutside);
  }, []);

  const currentOption = THEME_OPTIONS.find((t) => t.id === theme) || THEME_OPTIONS[1];
  const CurrentIcon = currentOption.icon;

  const getButtonLabel = () => {
    if (theme === 'obsidian') return 'Black';
    if (theme === 'warm') return 'Warm';
    return 'White';
  };

  return (
    <div className="relative inline-block text-left" ref={containerRef}>
      {/* Navbar Trigger Button */}
      <button
        onClick={() => setOpen(!open)}
        className="inline-flex items-center gap-2 px-3 py-1.5 rounded-full text-xs font-semibold border transition-all duration-200 shadow-2xs hover:scale-102 bg-white/90 text-slate-700 border-slate-200 hover:border-brand-purple hover:bg-slate-50 dark:bg-slate-900/90 dark:text-slate-200 dark:border-slate-700"
        title="Change Appearance Mode"
        aria-label="Change Appearance Mode"
        aria-expanded={open}
      >
        <CurrentIcon className="w-3.5 h-3.5 text-brand-purple dark:text-purple-400" />
        <span className="font-bold tracking-tight">{getButtonLabel()}</span>
        <ChevronDown className={`w-3 h-3 text-slate-400 transition-transform duration-200 ${open ? 'rotate-180' : ''}`} />
      </button>

      {/* Dropdown Popup Card (Exact Match to codexpetra.com/dsa screenshot) */}
      {open && (
        <div className="absolute right-0 mt-2.5 w-80 sm:w-88 rounded-2xl p-4 shadow-2xl border z-50 animate-celebrate-pop bg-white border-slate-200/90 text-slate-900 dark:bg-[#0B101D] dark:border-purple-900/40 dark:text-white dark:shadow-purple-950/50">
          {/* Header row */}
          <div className="flex items-center justify-between pb-3.5 mb-3 border-b border-slate-100 dark:border-slate-800/80">
            <div className="flex items-center gap-2">
              <Sparkles className="w-4 h-4 text-brand-purple dark:text-purple-400" />
              <span className="text-xs font-extrabold uppercase tracking-wider text-slate-800 dark:text-slate-200">
                Appearance Mode
              </span>
            </div>

            <span className="px-2.5 py-0.5 rounded-full text-[10px] font-black uppercase tracking-wider bg-purple-100 text-brand-purple border border-purple-200 dark:bg-purple-950/80 dark:text-purple-300 dark:border-purple-800/60">
              3 MODES
            </span>
          </div>

          {/* Theme Options List */}
          <div className="space-y-2">
            {THEME_OPTIONS.map((option) => {
              const isActive = theme === option.id;
              const Icon = option.icon;

              return (
                <button
                  key={option.id}
                  onClick={() => {
                    setTheme(option.id);
                    setOpen(false);
                  }}
                  className={`w-full flex items-center justify-between p-3 rounded-xl border text-left transition-all duration-200 group ${
                    isActive
                      ? 'bg-purple-50/70 border-brand-purple shadow-sm ring-1 ring-brand-purple/20 dark:bg-purple-950/50 dark:border-purple-500/80 dark:ring-purple-500/30'
                      : 'bg-transparent border-slate-200/60 hover:bg-slate-50 hover:border-slate-300 dark:border-slate-800/60 dark:hover:bg-slate-900/60 dark:hover:border-slate-700'
                  }`}
                >
                  <div className="flex items-center gap-3">
                    <div className={`w-9 h-9 rounded-xl flex items-center justify-center shrink-0 shadow-2xs ${option.iconBg}`}>
                      <Icon className={`w-4 h-4 ${option.iconColor}`} />
                    </div>

                    <div>
                      <div className="flex items-center gap-1.5">
                        <span className={`text-xs font-bold ${isActive ? 'text-brand-purple dark:text-purple-300' : 'text-slate-800 dark:text-slate-100'}`}>
                          {option.name}
                        </span>
                      </div>
                      <span className="block text-[11px] text-slate-500 dark:text-slate-400 font-normal leading-tight mt-0.5">
                        {option.tagline}
                      </span>
                    </div>
                  </div>

                  {isActive && (
                    <div className="w-5 h-5 rounded-full bg-brand-purple text-white flex items-center justify-center shadow-2xs shrink-0 ml-2 dark:bg-purple-600">
                      <Check className="w-3 h-3 stroke-[3]" />
                    </div>
                  )}
                </button>
              );
            })}
          </div>
        </div>
      )}
    </div>
  );
};