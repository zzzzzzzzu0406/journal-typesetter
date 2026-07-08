<template>
  <div class="home">
    <!-- 步骤 1: 上传 XML -->
    <section class="card">
      <h2>📤 上传 JATS XML</h2>
      <XmlUploader @parsed="onParsed" />
    </section>

    <!-- 步骤 2: 排版配置 -->
    <section class="card" v-if="articleData">
      <h2>⚙️ 排版配置</h2>
      <LayoutConfig @config-changed="onConfigChanged" />
    </section>

    <!-- 步骤 3: 生成 & 下载 -->
    <section class="card" v-if="articleData">
      <h2>📥 生成 PDF</h2>
      <PdfPreview :article="articleData" :config="layoutConfig" />
    </section>
  </div>
</template>

<script setup>
import { ref } from "vue";
import XmlUploader from "../components/XmlUploader.vue";
import LayoutConfig from "../components/LayoutConfig.vue";
import PdfPreview from "../components/PdfPreview.vue";

const articleData = ref(null);
const layoutConfig = ref({
  columns: 1,
  font_size: 10,
  page_size: "A4",
});

function onParsed(data) {
  articleData.value = data;
}

function onConfigChanged(config) {
  layoutConfig.value = { ...layoutConfig.value, ...config };
}
</script>

<style scoped>
.card {
  background: #fff;
  border-radius: 8px;
  padding: 24px;
  margin-bottom: 20px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
}
.card h2 {
  font-size: 18px;
  margin-bottom: 16px;
  border-bottom: 1px solid #eee;
  padding-bottom: 8px;
}
</style>
