import React, { useEffect } from 'react';
import { BrowserRouter } from 'react-router-dom';
import { Navbar } from './components/common/Navbar';
import { Footer } from './components/common/Footer';
import { DpdpConsentBanner } from './components/common/DpdpConsentBanner';
import { AppRoutes } from './routes';
import { ThemeProvider } from './context/ThemeContext';

export const App: React.FC = () => {
  useEffect(() => {
    const handleContextMenu = (e: MouseEvent) => {
      e.preventDefault();
    };
    document.addEventListener('contextmenu', handleContextMenu);
    return () => {
      document.removeEventListener('contextmenu', handleContextMenu);
    };
  }, []);

  return (
    <ThemeProvider>
      <BrowserRouter>
        <div className="min-h-screen flex flex-col font-sans transition-colors duration-200 selection:bg-brand-purple-light selection:text-brand-purple">
          <Navbar />
          <main className="flex-1">
            <AppRoutes />
          </main>
          <Footer />
          <DpdpConsentBanner />
        </div>
      </BrowserRouter>
    </ThemeProvider>
  );
};

export default App;