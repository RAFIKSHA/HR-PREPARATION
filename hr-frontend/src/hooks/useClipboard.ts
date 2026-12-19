import { useState, useCallback, useRef, useEffect } from 'react';

interface UseClipboardOptions {
  timeout?: number;
}

export function useClipboard(options: UseClipboardOptions = {}) {
  const { timeout = 2000 } = options;
  const [copied, setCopied] = useState(false);
  const [error, setError] = useState<Error | null>(null);
  const timerRef = useRef<number | null>(null);

  useEffect(() => {
    return () => {
      if (timerRef.current) {
        clearTimeout(timerRef.current);
      }
    };
  }, []);

  const copy = useCallback(
    async (text: string): Promise<boolean> => {
      if (timerRef.current) {
        clearTimeout(timerRef.current);
      }

      try {
        if (navigator.clipboard && window.isSecureContext) {
          await navigator.clipboard.writeText(text);
        } else {
          // Fallback for non-HTTPS or restricted iframe environments
          const textArea = document.createElement('textarea');
          textArea.value = text;
          textArea.style.position = 'fixed';
          textArea.style.left = '-999999px';
          textArea.style.top = '-999999px';
          document.body.appendChild(textArea);
          textArea.focus();
          textArea.select();
          const successful = document.execCommand('copy');
          textArea.remove();
          if (!successful) {
            throw new Error('Fallback copy command failed');
          }
        }

        setCopied(true);
        setError(null);
        timerRef.current = window.setTimeout(() => setCopied(false), timeout);
        return true;
      } catch (err) {
        console.warn('Clipboard copy error:', err);
        setError(err instanceof Error ? err : new Error('Failed to copy to clipboard'));
        setCopied(false);
        return false;
      }
    },
    [timeout]
  );

  return { copied, copy, error };
}
