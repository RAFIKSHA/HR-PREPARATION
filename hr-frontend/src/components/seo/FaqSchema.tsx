import React, { useEffect } from 'react';
import { QuestionDetail } from '../../api/types';

interface FaqSchemaProps {
  question: QuestionDetail;
}

export const FaqSchema: React.FC<FaqSchemaProps> = ({ question }) => {
  useEffect(() => {
    // Inject FAQPage JSON-LD schema into head with XSS escaping
    const schemaId = 'faq-json-ld';
    let scriptTag = document.getElementById(schemaId) as HTMLScriptElement | null;

    if (!scriptTag) {
      scriptTag = document.createElement('script');
      scriptTag.id = schemaId;
      scriptTag.type = 'application/ld+json';
      document.head.appendChild(scriptTag);
    }

    const answersList = question.answer_versions.map((ver) => ({
      '@type': 'Answer',
      text: `[${ver.profile_label} Version]: ${ver.sample_response}`,
    }));

    const schemaData = {
      '@context': 'https://schema.org',
      '@type': 'FAQPage',
      mainEntity: [
        {
          '@type': 'Question',
          name: question.text,
          acceptedAnswer: answersList[0] || undefined,
          suggestedAnswer: answersList.slice(1),
        },
      ],
    };

    // Safe injection: escape any '<' as '\\u003c' to prevent script breakout
    scriptTag.text = JSON.stringify(schemaData).replace(/</g, '\\u003c');

    return () => {
      // Clean up on unmount
      const existing = document.getElementById(schemaId);
      if (existing) existing.remove();
    };
  }, [question]);

  return null;
};
