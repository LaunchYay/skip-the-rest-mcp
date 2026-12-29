import type { Tool } from 'ai';

/** The answer of https://skiptherest.com/api as it came: prices carry `seen_at` with the maker's page and the day. */
export type Answer = Record<string, unknown>;

export declare const softwareCost: Tool<{ tool: string; people: number }, Answer>;
export declare const findSoftware: Tool<{ words: string; people?: number | undefined }, Answer>;
export declare const compareSoftware: Tool<{ tools: string[]; people?: number | undefined }, Answer>;
export declare const softwareTools: {
  softwareCost: typeof softwareCost;
  findSoftware: typeof findSoftware;
  compareSoftware: typeof compareSoftware;
};
