import React from 'react';
import { AnswerProfileType } from '../../api/types';
import { GraduationCap, Briefcase, Code2, MessageSquare, Shield, Sparkles, Check } from 'lucide-react';

interface TabItem {
  id: AnswerProfileType;
  label: string;
  tagline: string;
  icon: React.ComponentType<{ className?: string }>;
}

export const PROFILE_TABS: TabItem[] = [
  { id: 'fresher', label: 'Fresher', tagline: 'Campus & academic focus', icon: GraduationCap },
  { id: 'experienced', label: 'Experienced', tagline: 'Impact & collaboration', icon: Briefcase },
  { id: 'technical', label: 'Technical', tagline: 'Engineering depth & clarity', icon: Code2 },
  { id: 'simple', label: 'Simple English', tagline: 'Plain words & conversational', icon: MessageSquare },
  { id: 'professional', label: 'Professional', tagline: 'Corporate etiquette & diplomacy', icon: Shield },
  { id: 'internship', label: 'Internship', tagline: 'Learning agility & curiosity', icon: Sparkles },
];

interface AnswerVersionsProps {
  availableProfiles: AnswerProfileType[];
  activeProfile: AnswerProfileType;
  onSelectProfile: (profile: AnswerProfileType) => void;
}

export const AnswerVersionsTabs: React.FC<AnswerVersionsProps> = ({
  availableProfiles,
  activeProfile,
  onSelectProfile,
}) => {
  return (
    <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-3">
      {PROFILE_TABS.map((tab) => {
        const isAvailable = availableProfiles.includes(tab.id);
        const isActive = activeProfile === tab.id;
        const Icon = tab.icon;

        if (!isAvailable) return null;

        return (
          <button
            key={tab.id}
            onClick={() => onSelectProfile(tab.id)}
            className={`relative p-3.5 sm:p-4 rounded-2xl border text-left transition-all duration-200 flex flex-col justify-between group ${
              isActive
                ? 'bg-purple-50/60 border-brand-purple shadow-sm ring-1 ring-brand-purple/20'
                : 'bg-white border-slate-200/90 hover:border-slate-300 hover:bg-slate-50/60'
            }`}
          >
            {/* Top row: Icon + Active checkmark */}
            <div className="flex items-center justify-between w-full mb-2.5">
              <div
                className={`w-8 h-8 rounded-xl flex items-center justify-center transition-colors ${
                  isActive
                    ? 'bg-brand-purple text-white shadow-2xs'
                    : 'bg-slate-100 text-slate-600 group-hover:bg-slate-200'
                }`}
              >
                <Icon className="w-4 h-4" />
              </div>

              {isActive && (
                <div className="w-5 h-5 rounded-full bg-brand-purple text-white flex items-center justify-center shadow-2xs">
                  <Check className="w-3 h-3 stroke-[3]" />
                </div>
              )}
            </div>

            {/* Label & Tagline */}
            <div>
              <span
                className={`block font-bold text-xs sm:text-sm tracking-tight ${
                  isActive ? 'text-brand-purple' : 'text-slate-800'
                }`}
              >
                {tab.label}
              </span>
              <span className="block text-[11px] text-slate-400 font-normal leading-tight mt-0.5 line-clamp-1">
                {tab.tagline}
              </span>
            </div>
          </button>
        );
      })}
    </div>
  );
};