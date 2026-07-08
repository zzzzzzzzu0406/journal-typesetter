import axios from "axios";

const api = axios.create({
  baseURL: "/api",
  timeout: 60000,
});

/** 上传 JATS XML 文件并解析 */
export function uploadXml(file) {
  const formData = new FormData();
  formData.append("file", file);
  return api.post("/upload", formData);
}

/** 生成 PDF */
export function generatePdf(file, config) {
  const formData = new FormData();
  formData.append("file", file);
  formData.append("columns", config.columns || 1);
  formData.append("font_size", config.font_size || 10);
  return api.post("/generate", formData);
}

/** 获取预览配置 */
export function getPreviewConfig() {
  return api.get("/preview");
}
