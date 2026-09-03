import path from "path"
import { FilePath } from "./path"
import { globby } from "globby"

export function toPosixPath(fp: string): string {
  return fp.split(path.sep).join("/")
}

export async function glob(
  pattern: string,
  cwd: string,
  ignorePatterns: string[],
): Promise<FilePath[]> {
  const fps = (
    await globby(pattern, {
      cwd,
      ignore: ignorePatterns,
      // site/content is generated and intentionally Git-ignored. Quartz must
      // still read it; publication filtering is handled by ignorePatterns and
      // scripts/prepare-site-content.py.
      gitignore: false,
    })
  ).map(toPosixPath)
  return fps as FilePath[]
}
