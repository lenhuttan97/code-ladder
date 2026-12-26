import path from "node:path";
import { DefaultCatalogBuilder } from "./services/impl/DefaultCatalogBuilder";
import { FsLessonReader } from "./services/impl/FsLessonReader";
import { MarkdownRoadmapParser } from "./services/impl/MarkdownRoadmapParser";
import { UnifiedMarkdownRenderer } from "./services/impl/UnifiedMarkdownRenderer";
import type { MarkdownRenderer } from "./services/markdownRenderer";
import type { Catalog } from "./types";

let catalog: Catalog | undefined;

export function getCatalog(): Catalog {
  const repoRoot = path.join(process.cwd(), "..");
  catalog ??= new DefaultCatalogBuilder(repoRoot, new MarkdownRoadmapParser(), new FsLessonReader(repoRoot)).build();
  return catalog;
}

let renderer: MarkdownRenderer | undefined;

export function getMarkdownRenderer(): MarkdownRenderer {
  return (renderer ??= new UnifiedMarkdownRenderer());
}
