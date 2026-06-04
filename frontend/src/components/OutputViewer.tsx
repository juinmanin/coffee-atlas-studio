'use client';

import { useMemo, useState } from 'react';
import { Episode } from '@/lib/types';

const TABS = ['story', 'music', 'prompts', 'youtube'] as const;

export default function OutputViewer({ episode }: { episode: Episode | null }) {
  const [tab, setTab] = useState<(typeof TABS)[number]>('story');
  const content = useMemo(() => {
    if (!episode) return '';
    if (tab === 'story') return episode.story_ko || '';
    if (tab === 'music') return episode.flow_music_prompt || '';
    if (tab === 'prompts') return [episode.flow_video_prompt || '', ...(episode.image_prompts || [])].join('\n');
    return JSON.stringify(episode.youtube_package || {}, null, 2);
  }, [episode, tab]);

  const copy = async () => {
    await navigator.clipboard.writeText(content);
  };

  return (
    <div className="border rounded-lg bg-white p-4 h-full flex flex-col">
      <div className="flex gap-2 mb-3">
        {TABS.map((item) => (
          <button key={item} className={`px-2 py-1 text-sm rounded ${tab === item ? 'bg-zinc-900 text-white' : 'bg-zinc-200'}`} onClick={() => setTab(item)}>
            {item === 'story' ? '스토리(KR)' : item === 'music' ? '음악 프롬프트' : item === 'prompts' ? '이미지/비디오 프롬프트' : 'YouTube 메타데이터'}
          </button>
        ))}
      </div>
      <pre className="text-xs whitespace-pre-wrap flex-1 overflow-auto bg-zinc-50 rounded p-3">{content || '출력 없음'}</pre>
      <button className="mt-3 px-3 py-2 bg-zinc-800 text-white rounded" onClick={copy}>복사</button>
    </div>
  );
}
