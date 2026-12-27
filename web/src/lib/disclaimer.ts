export function decideDisclaimer({ navigationType, referrer, host, acknowledged }: {
  navigationType: string; referrer: string; host: string; acknowledged: boolean;
}): { clear: boolean; show: boolean } {
  // A reload keeps the outside referrer, so only a real navigation counts as arriving.
  const arriving = navigationType === "navigate" && URL.canParse(referrer) && new URL(referrer).host !== host;
  return { clear: arriving && acknowledged, show: arriving || !acknowledged };
}
