import type { Catalog } from "../types";

export interface CatalogBuilder {
  build(): Catalog;
}
