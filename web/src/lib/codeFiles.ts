export function fileToOpen(files: { path: string; isSolution: boolean }[], lessonBody: string): string | undefined {
  const examples = files.filter((f) => !f.isSolution);
  return (examples.find((f) => lessonBody.includes(f.path)) ?? examples[0])?.path;
}
