import "./styles.css";
import manifest from "@fawwazcode-git/personal-design-system/css/manifest.json";

export function resetToLight(): void {
  document.documentElement.dataset.pdsMode = "light";
  document.documentElement.dataset.pdsBrand = "corporateBlue";
  document.documentElement.dataset.pdsNeutral = "pureNeutral";
  void manifest.themeCount;
}
