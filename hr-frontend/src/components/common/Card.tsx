import React, { ReactNode } from 'react';

interface CardProps {
  children: ReactNode;
  className?: string;
  variant?: 'default' | 'elevated' | 'glass' | 'gradient';
  id?: string;
  onClick?: () => void;
}

export const Card: React.FC<CardProps> = ({
  children,
  className = '',
  variant = 'default',
  id,
  onClick,
}) => {
  const variantStyles = {
    default: 'bg-white rounded-3xl border border-slate-200/90 shadow-2xs',
    elevated: 'bg-white rounded-3xl border border-slate-200/90 shadow-sm hover:shadow-md transition-shadow',
    glass: 'bg-white/80 backdrop-blur-md rounded-3xl border border-white/40 shadow-sm',
    gradient: 'rounded-3xl border border-purple-200/70 bg-gradient-to-r from-purple-100/70 via-indigo-50/50 to-purple-50/70 shadow-sm',
  };

  return (
    <div
      id={id}
      onClick={onClick}
      className={`${variantStyles[variant]} ${className}`}
    >
      {children}
    </div>
  );
};
