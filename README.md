# luisfjacovine.github.io

Portfólio de Luís Fernando Jacovine Lopes, analista de BI e dados: [luisfjacovine.github.io](https://luisfjacovine.github.io).

Site estático gerado por um script Python, sem framework:

- `src/cases/*.md`: um arquivo por projeto, com frontmatter YAML e texto em Markdown;
- `src/site.yaml`: dados gerais da página inicial;
- `src/assets/`: CSS, JavaScript e ícone;
- `build.py`: gera o site em `docs/`, publicado pelo GitHub Pages.

```bash
pip install markdown pyyaml
python build.py
python -m http.server 8000 --directory docs
```
