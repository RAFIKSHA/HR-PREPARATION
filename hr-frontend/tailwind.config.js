/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        brand: {
          navy: {
            DEFAULT: '#0F172A', // Slate 900
            deep: '#0B132B',
            dark: '#1E1B4B',    // Deep Indigo/Navy
            surface: '#1E293B', // Slate 800
          },
          purple: {
            light: '#F5F3FF',   // Purple 50
            border: '#EDE9FE',  // Soft border Purple 100
            DEFAULT: '#7C3AED', // Brand Violet 600
            hover: '#6D28D9',   // Violet 700
            dark: '#4C1D95',    // Violet 900
          },
          // CodexPetra Signature 3-Color Ribbon Tokens
          nexus: {
            cyan: '#00A3FF',    // Ribbon C (Logic & Clarity)
            purple: '#7C3AED',  // Ribbon X lower (Convergence & Growth)
            magenta: '#D946EF', // Ribbon X midpoint (Vibrancy)
            amber: '#FF7A00',   // Ribbon X upper (Achievement & Warmth)
          },
          accent: {
            indigo: '#6366F1',
            teal: '#0D9488',
            amber: '#D97706',
          }
        }
      },
      animation: {
        'gradient-flow': 'gradientFlow 6s ease infinite',
        'celebrate-pop': 'celebratePop 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275) forwards',
        'shimmer': 'shimmer 2.5s infinite',
      },
      keyframes: {
        gradientFlow: {
          '0%, 100%': { backgroundPosition: '0% 50%' },
          '50%': { backgroundPosition: '100% 50%' },
        },
        celebratePop: {
          '0%': { transform: 'scale(0.85)', opacity: '0.5' },
          '60%': { transform: 'scale(1.08)', opacity: '1' },
          '100%': { transform: 'scale(1)', opacity: '1' },
        },
        shimmer: {
          '100%': { transform: 'translateX(100%)' },
        },
      },
      fontFamily: {
        sans: [
          'Inter',
          '-apple-system',
          'BlinkMacSystemFont',
          '"Segoe UI"',
          'Roboto',
          'sans-serif',
        ],
      },
      boxShadow: {
        'soft-purple': '0 4px 20px -2px rgba(124, 58, 237, 0.08)',
        'card': '0 1px 3px 0 rgba(0, 0, 0, 0.05), 0 1px 2px -1px rgba(0, 0, 0, 0.05)',
      }
    },
  },
  plugins: [],
}
