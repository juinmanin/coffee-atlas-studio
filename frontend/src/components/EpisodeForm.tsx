'use client';

import { useState } from 'react';

interface Props {
  onGenerate: (worldId: string, characterIds: string[]) => void;
}

export default function EpisodeForm({ onGenerate }: Props) {
  const [worldId, setWorldId] = useState('');
  const [characterIds, setCharacterIds] = useState('');

  return (
    <div className="space-y-2">
      <input className="w-full border rounded p-2" placeholder="world_id" value={worldId} onChange={(e) => setWorldId(e.target.value)} />
      <input className="w-full border rounded p-2" placeholder="character_ids (comma separated)" value={characterIds} onChange={(e) => setCharacterIds(e.target.value)} />
      <button
        className="w-full px-3 py-2 bg-zinc-900 text-white rounded"
        onClick={() => onGenerate(worldId, characterIds.split(',').map((v) => v.trim()).filter(Boolean))}
      >
        AI 에피소드 생성
      </button>
    </div>
  );
}
