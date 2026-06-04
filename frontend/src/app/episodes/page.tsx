'use client';

import { useState } from 'react';
import AutoToggle from '@/components/AutoToggle';
import EpisodeForm from '@/components/EpisodeForm';
import OutputViewer from '@/components/OutputViewer';
import QATrafficLight from '@/components/QATrafficLight';
import { episodesApi } from '@/lib/api';
import { Episode, QAResult } from '@/lib/types';

export default function EpisodesPage() {
  const [episode, setEpisode] = useState<Episode | null>(null);
  const [qaResult, setQaResult] = useState<QAResult | null>(null);
  const [fullAuto, setFullAuto] = useState(false);

  return (
    <div className="space-y-4">
      <h1 className="text-2xl font-bold">에피소드 생성 & QA 대시보드</h1>
      <div className="grid lg:grid-cols-3 gap-4 min-h-[520px]">
        <div className="bg-white border rounded-lg p-4 space-y-4">
          <EpisodeForm
            onGenerate={async (worldId, characterIds) => {
              const generated = await episodesApi.generate({ world_id: worldId, character_ids: characterIds });
              setEpisode(generated);
              setQaResult(null);
            }}
          />
          <AutoToggle enabled={fullAuto} onChange={setFullAuto} />
        </div>

        <OutputViewer episode={episode} />

        <div className="bg-white border rounded-lg p-4 space-y-3">
          <QATrafficLight result={qaResult} />
          <button
            className="w-full px-3 py-2 bg-blue-700 text-white rounded"
            disabled={!episode}
            onClick={async () => {
              if (!episode) return;
              setQaResult(await episodesApi.runQa(episode.episode_id));
            }}
          >
            QA 검사 실행
          </button>
          <button
            className="w-full px-3 py-2 bg-green-700 text-white rounded"
            disabled={!episode}
            onClick={async () => {
              if (!episode) return;
              const approved = await episodesApi.approve(episode.episode_id);
              setEpisode({ ...episode, status: approved.status as Episode['status'] });
            }}
          >
            승인
          </button>
          <button
            className="w-full px-3 py-2 bg-zinc-800 text-white rounded"
            disabled={!episode}
            onClick={async () => {
              if (!episode) return;
              await navigator.clipboard.writeText(JSON.stringify(episode, null, 2));
            }}
          >
            수동 복사용 JSON 복사
          </button>
        </div>
      </div>
    </div>
  );
}
