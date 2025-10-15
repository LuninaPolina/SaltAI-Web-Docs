import sys
from pathlib import Path
from typing import Dict, List
import yaml


def scan_node_docs(nodes_md_dir: Path) -> Dict[str, List[Dict[str, str]]]:
    """
    Scan the nodes/md directory and build a navigation structure.
    """
    if not nodes_md_dir.exists():
        print(f"Warning: {nodes_md_dir} does not exist")
        return {}

    categories = {}

    for md_file in sorted(nodes_md_dir.rglob("*.md")):
        rel_path = md_file.relative_to(nodes_md_dir)
        parts = rel_path.parts
        if len(parts) < 2:
            continue

        category = parts[0]
        mkdocs_path = f"nodes/md/{rel_path}"
        filename = md_file.stem
        title = filename.replace("-", " ").replace("_", " ").title()
        if category not in categories:
            categories[category] = []
        categories[category].append({
            "title": title,
            "path": mkdocs_path
        })
    return categories


def update_mkdocs_yaml(mkdocs_path: Path, categories: Dict[str, List[Dict[str, str]]]) -> None:
    """
    Update the mkdocs.yml file with auto-generated nodes navigation.
    Preserves manually added nodes and only updates the "Auto-Generated Nodes" section.
    """
    # Load existing mkdocs.yml
    with open(mkdocs_path, 'r') as f:
        config = yaml.safe_load(f)

    if 'nav' not in config:
        print("Error: No 'nav' section found in mkdocs.yml")
        return
    nav = config['nav']
    # Find the "Nodes" section
    nodes_index = None
    for i, item in enumerate(nav):
        if isinstance(item, dict) and 'Nodes' in item:
            nodes_index = i
            break
    if nodes_index is None:
        print("Warning: No 'Nodes' section found in navigation")
        return

    # Get existing Nodes structure
    nodes_section = nav[nodes_index]['Nodes']
    # Build auto-generated section
    auto_generated = []
    for category, items in sorted(categories.items()):
        category_name = category.replace("_", " ").title()
        category_items = []
        for item in sorted(items, key=lambda x: x['title']):
            category_items.append({item['title']: item['path']})

        auto_generated.append({category_name: category_items})

    # Replace or add "Auto-Generated Nodes" section
    auto_gen_index = None
    for i, item in enumerate(nodes_section):
        if isinstance(item, dict) and 'Auto-Generated Nodes' in item:
            auto_gen_index = i
            break

    if auto_gen_index is not None:
        # Replace existing
        nodes_section[auto_gen_index] = {"Auto-Generated Nodes": auto_generated}
    else:
        # Append to end
        nodes_section.append({"Auto-Generated Nodes": auto_generated})

    # Write back to mkdocs.yml
    with open(mkdocs_path, 'w') as f:
        yaml.dump(config, f, default_flow_style=False, sort_keys=False, allow_unicode=True)

    print(f"✅ Updated mkdocs.yml with {len(categories)} categories")


def main():
    if len(sys.argv) != 2:
        print("Usage: python scripts/update_mkdocs_nav.py <docs_dir>")
        sys.exit(1)

    docs_dir = Path(sys.argv[1])
    mkdocs_path = Path("mkdocs.yml")
    nodes_md_dir = docs_dir / "nodes" / "md"

    print(f"Scanning node documentation in: {nodes_md_dir}")
    categories = scan_node_docs(nodes_md_dir)

    print(f"Found {sum(len(items) for items in categories.values())} node documentation files")

    if categories:
        print(f"Updating {mkdocs_path}")
        update_mkdocs_yaml(mkdocs_path, categories)
    else:
        print("No node documentation found - skipping mkdocs.yml update")


if __name__ == "__main__":
    main()
