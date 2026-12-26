import { SiteHeader } from "../components/SiteHeader";
import { vi } from "../messages/vi";

export default function Home() {
  return (
    <>
      <SiteHeader />
      <main id="content"><h1>{vi.siteName}</h1></main>
    </>
  );
}
