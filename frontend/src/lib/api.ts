import { Character, Episode, QAResult, World } from './types';

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

async function request<T>(path: string, options?: RequestInit): Promise<T> {
  const response = await fetch(`${API_URL}${path}`, {
    headers: { 'Content-Type': 'application/json', ...(options?.headers || {}) },
    ...options,
  });
  if (!response.ok) {
    throw new Error(`API error ${response.status}: ${await response.text()}`);
  }
  if (response.status === 204) return null as T;
  return response.json() as Promise<T>;
}

export const worldsApi = {
  list: () => request<World[]>('/api/v1/worlds'),
  create: (payload: Omit<World, 'world_id'>) => request<World>('/api/v1/worlds', { method: 'POST', body: JSON.stringify(payload) }),
  get: (worldId: string) => request<World>(`/api/v1/worlds/${worldId}`),
  update: (worldId: string, payload: Partial<Omit<World, 'world_id'>>) =>
    request<World>(`/api/v1/worlds/${worldId}`, { method: 'PUT', body: JSON.stringify(payload) }),
  remove: (worldId: string) => request<{ deleted: boolean }>(`/api/v1/worlds/${worldId}`, { method: 'DELETE' }),
};

export const charactersApi = {
  list: (worldId?: string) => request<Character[]>(`/api/v1/characters${worldId ? `?world_id=${encodeURIComponent(worldId)}` : ''}`),
  create: (payload: Character) => request<Character>('/api/v1/characters', { method: 'POST', body: JSON.stringify(payload) }),
  get: (charId: string) => request<Character>(`/api/v1/characters/${charId}`),
  update: (charId: string, payload: Partial<Omit<Character, 'char_id' | 'world_id'>>) =>
    request<Character>(`/api/v1/characters/${charId}`, { method: 'PUT', body: JSON.stringify(payload) }),
  remove: (charId: string) => request<{ deleted: boolean }>(`/api/v1/characters/${charId}`, { method: 'DELETE' }),
};

export const episodesApi = {
  list: () => request<Episode[]>('/api/v1/episodes'),
  create: (payload: Episode) => request<Episode>('/api/v1/episodes', { method: 'POST', body: JSON.stringify(payload) }),
  get: (episodeId: string) => request<Episode>(`/api/v1/episodes/${episodeId}`),
  update: (episodeId: string, payload: Partial<Omit<Episode, 'episode_id' | 'world_id'>>) =>
    request<Episode>(`/api/v1/episodes/${episodeId}`, { method: 'PUT', body: JSON.stringify(payload) }),
  generate: (payload: { world_id: string; character_ids: string[]; album_id?: string }) =>
    request<Episode>('/api/v1/episodes/generate', { method: 'POST', body: JSON.stringify(payload) }),
  runQa: (episodeId: string) => request<QAResult>(`/api/v1/episodes/${episodeId}/qa`, { method: 'POST' }),
  approve: (episodeId: string) => request<{ episode_id: string; status: string }>(`/api/v1/episodes/${episodeId}/approve`, { method: 'POST' }),
  remove: (episodeId: string) => request<{ deleted: boolean }>(`/api/v1/episodes/${episodeId}`, { method: 'DELETE' }),
};
