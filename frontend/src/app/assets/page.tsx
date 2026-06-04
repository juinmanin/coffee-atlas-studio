'use client';

import { useEffect, useState } from 'react';
import AssetTracker from '@/components/AssetTracker';
import { episodesApi } from '@/lib/api';
import { Episode } from '@/lib/types';

export default function AssetsPage() {
  const [episodes, setEpisodes] = useState<Episode[]>([]);

  useEffect(() => {
    episodesApi.list().then(setEpisodes).catch(() => setEpisodes([]));
  }, []);

  return (
    <div className="space-y-4">
      <h1 className="text-2xl font-bold">자산 & 업로드 관리자</h1>
      <AssetTracker episodes={episodes} />
    </div>
  );
}
