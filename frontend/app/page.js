"use client";

import { useState } from "react";
import "./globals.css";

export default function Page() {
  const [prompt, setPrompt] = useState("Cria um Reel curto com 3 dicas práticas para melhorar retenção no Instagram.");
  const [niche, setNiche] = useState("marketing digital");
  const [project, setProject] = useState(null);
  const [video, setVideo] = useState(null);
  const [log, setLog] = useState("");

  function append(msg) {
    setLog((l) => (l ? l + "\n" + msg : msg));
  }

  async function createProject() {
    append("A criar projeto...");
    const res = await fetch("/api/projects", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ prompt, niche })
    });
    if (!res.ok) {
      append("Erro a criar projeto: " + (await res.text()));
      return;
    }
    const data = await res.json();
    setProject(data);
    append("Projeto criado: #" + data.id);
  }

  async function uploadVideo() {
    if (!project) return append("Cria um projeto primeiro.");
    if (!video) return append("Seleciona um vídeo primeiro.");

    append("A enviar vídeo...");
    const form = new FormData();
    form.append("video", video);

    const res = await fetch(`/api/projects/${project.id}/video`, {
      method: "POST",
      body: form
    });

    const txt = await res.text();
    if (!res.ok) return append("Erro upload: " + txt);

    append("Upload OK: " + txt);
  }

  async function generatePackaging() {
    if (!project) return append("Cria um projeto primeiro.");
    append("A gerar packaging...");
    const res = await fetch(`/api/projects/${project.id}/packaging`, { method: "POST" });
    const txt = await res.text();
    if (!res.ok) return append("Erro packaging: " + txt);
    append("Packaging OK: " + txt);
  }

  async function render() {
    if (!project) return append("Cria um projeto primeiro.");
    append("A iniciar render...");
    const res = await fetch(`/api/projects/${project.id}/render`, { method: "POST" });
    const txt = await res.text();
    if (!res.ok) return append("Erro render: " + txt);
    append("Render queued: " + txt);
  }

  async function refreshStatus() {
    if (!project) return append("Cria um projeto primeiro.");
    const res = await fetch(`/api/projects/${project.id}/status`);
    const txt = await res.text();
    if (!res.ok) return append("Erro status: " + txt);
    append("Status: " + txt);
  }

  async function publish() {
    if (!project) return append("Cria um projeto primeiro.");
    const res = await fetch(`/api/projects/${project.id}/publish`, { method: "POST" });
    const txt = await res.text();
    if (!res.ok) return append("Erro publish: " + txt);
    append("Publish (stub): " + txt);
  }

  return (
    <div className="container">
      <h1>InstaBoost AI (MVP)</h1>
      <p className="small">Fluxo: criar projeto → upload vídeo → gerar packaging → render → publicar (stub).</p>

      <div className="card">
        <label>Prompt</label>
        <textarea rows={4} value={prompt} onChange={(e) => setPrompt(e.target.value)} />
        <div style={{ height: 10 }} />
        <label>Nicho</label>
        <input type="text" value={niche} onChange={(e) => setNiche(e.target.value)} />
        <div style={{ height: 10 }} />
        <button onClick={createProject}>1) Criar projeto</button>
        {project && <p className="small">Projeto atual: #{project.id}</p>}
      </div>

      <div className="card">
        <label>Upload de vídeo (opcional — o render espera um vídeo)</label>
        <input type="file" accept="video/*" onChange={(e) => setVideo(e.target.files?.[0] || null)} />
        <div style={{ height: 10 }} />
        <button className="secondary" onClick={uploadVideo}>2) Upload vídeo</button>
      </div>

      <div className="card row">
        <button className="secondary" onClick={generatePackaging}>3) Gerar packaging</button>
        <button className="secondary" onClick={render}>4) Render (Celery)</button>
        <button className="secondary" onClick={refreshStatus}>Atualizar status</button>
        <button className="secondary" onClick={publish}>5) Publicar (stub)</button>
      </div>

      <div className="card">
        <label>Log</label>
        <pre style={{ minHeight: 140 }}>{log || "—"}</pre>
      </div>
    </div>
  );
}
