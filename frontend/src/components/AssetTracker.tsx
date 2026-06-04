import { Episode } from '@/lib/types';

export default function AssetTracker({ episodes }: { episodes: Episode[] }) {
  const copy = async (text: string) => navigator.clipboard.writeText(text);

  return (
    <div className="grid gap-3">
      {episodes.map((episode) => (
        <div key={episode.episode_id} className="border rounded-lg p-4 bg-white">
          <div className="flex items-center justify-between">
            <h3 className="font-semibold">{episode.title_ko}</h3>
            <span className="text-xs px-2 py-1 rounded bg-zinc-200">{episode.status}</span>
          </div>
          <p className="text-xs text-zinc-500 mt-1">
            생성일: {episode.created_at ? new Date(episode.created_at).toLocaleDateString() : '-'}
          </p>
          <div className="mt-3 flex flex-wrap gap-2">
            <button className="px-3 py-1 text-sm bg-zinc-800 text-white rounded" onClick={() => copy(episode.youtube_package?.title || episode.title_ko)}>제목 복사</button>
            <button className="px-3 py-1 text-sm bg-zinc-800 text-white rounded" onClick={() => copy(episode.youtube_package?.description_ko || '')}>설명문 복사</button>
            <span className="text-xs px-2 py-1 rounded bg-blue-100 text-blue-700">YouTube 대기</span>
            <span className="text-xs px-2 py-1 rounded bg-purple-100 text-purple-700">유통사 대기</span>
            <button className="px-3 py-1 text-sm bg-red-600 text-white rounded">YouTube 업로드</button>
            <button className="px-3 py-1 text-sm bg-green-700 text-white rounded">유통사 전송</button>
          </div>
        </div>
      ))}
    </div>
  );
}
