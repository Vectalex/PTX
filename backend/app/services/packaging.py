def build_packaging(prompt: str, niche: str) -> dict:
    niche = (niche or "").strip()
    # MVP template (no LLM needed to run)
    hooks = [
        "1) Começa com uma promessa clara em 1 frase.",
        "2) Mostra o resultado antes do processo.",
        "3) Fecha com um CTA simples (comentar, guardar, partilhar).",
    ]
    caption = (
        f"{prompt.strip()}\n\n"
        f"✅ Nicho: {niche or 'geral'}\n"
        "📌 Guarda este post para rever depois.\n"
        "💬 Diz nos comentários qual destes vais aplicar hoje."
    )
    hashtags = " ".join([
        "#instagramtips", "#reels", "#criacaodeconteudo",
        "#marketingdigital" if "market" in niche.lower() else "#conteudo",
        "#socialmedia", "#viral"
    ])
    return {"caption": caption, "hashtags": hashtags, "hooks": "\n".join(hooks)}
