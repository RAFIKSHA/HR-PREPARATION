import { useState, useCallback, useEffect, useRef } from 'react';

interface UseSpeechOptions {
  rate?: number;
  pitch?: number;
  lang?: string;
}

export function useSpeechSynthesis(options: UseSpeechOptions = {}) {
  const { rate = 0.95, pitch = 1.0, lang = 'en-US' } = options;
  const [isPlaying, setIsPlaying] = useState(false);
  const [isSupported, setIsSupported] = useState(false);
  const utteranceRef = useRef<SpeechSynthesisUtterance | null>(null);

  useEffect(() => {
    setIsSupported(typeof window !== 'undefined' && 'speechSynthesis' in window);

    // Security & resource cleanup: cancel speech on component unmount
    return () => {
      if (typeof window !== 'undefined' && 'speechSynthesis' in window) {
        window.speechSynthesis.cancel();
      }
    };
  }, []);

  const sanitizeForSpeech = (rawText: string): string => {
    return rawText
      .replace(/[•\*\_\#\~`]/g, '')
      .replace(/\[.*?\]/g, '')
      .replace(/\s+/g, ' ')
      .trim();
  };

  const stop = useCallback(() => {
    if (!isSupported) return;
    window.speechSynthesis.cancel();
    setIsPlaying(false);
  }, [isSupported]);

  const speak = useCallback(
    (text: string) => {
      if (!isSupported) {
        alert('Text-to-speech is not supported in this browser environment.');
        return;
      }

      window.speechSynthesis.cancel();
      const clean = sanitizeForSpeech(text);
      if (!clean) return;

      const utterance = new SpeechSynthesisUtterance(clean);
      utterance.rate = rate;
      utterance.pitch = pitch;
      utterance.lang = lang;

      utterance.onend = () => {
        setIsPlaying(false);
      };

      utterance.onerror = (e) => {
        // Interrupted is normal when user clicks stop
        if (e.error !== 'interrupted') {
          console.warn('Speech synthesis error:', e);
        }
        setIsPlaying(false);
      };

      utteranceRef.current = utterance;
      setIsPlaying(true);
      window.speechSynthesis.speak(utterance);
    },
    [isSupported, rate, pitch, lang]
  );

  const toggle = useCallback(
    (text: string) => {
      if (isPlaying) {
        stop();
      } else {
        speak(text);
      }
    },
    [isPlaying, stop, speak]
  );

  return { speak, stop, toggle, isPlaying, isSupported };
}
