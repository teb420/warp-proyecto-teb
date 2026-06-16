from __future__ import annotations

import argparse
from pathlib import Path

from src.feature_manager import FeatureStore


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="warp-proyecto-teb",
        description="CLI para gestionar funcionalidades base del proyecto.",
    )
    parser.add_argument(
        "--db",
        default="data/features.json",
        help="Ruta al archivo de datos JSON (por defecto: data/features.json).",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("init", help="Inicializa el almacenamiento local.")

    add_parser = subparsers.add_parser("add", help="Agrega una nueva funcionalidad.")
    add_parser.add_argument("title", help="Título de la funcionalidad.")
    add_parser.add_argument(
        "-d",
        "--description",
        default="",
        help="Descripción opcional.",
    )

    list_parser = subparsers.add_parser("list", help="Lista funcionalidades.")
    list_parser.add_argument(
        "--all",
        action="store_true",
        help="Incluye funcionalidades completadas.",
    )

    done_parser = subparsers.add_parser("done", help="Marca una funcionalidad como completada.")
    done_parser.add_argument("id", type=int, help="ID de la funcionalidad.")

    remove_parser = subparsers.add_parser("remove", help="Elimina una funcionalidad por ID.")
    remove_parser.add_argument("id", type=int, help="ID de la funcionalidad.")

    return parser


def print_feature(item: dict) -> None:
    status = "✓" if item["done"] else "•"
    description = item["description"] or "Sin descripción"
    print(f"[{status}] #{item['id']} {item['title']} - {description}")


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    store = FeatureStore(Path(args.db))

    if args.command == "init":
        store.initialize()
        print(f"Almacenamiento inicializado en: {Path(args.db)}")
        return 0

    if args.command == "add":
        item = store.add_feature(args.title, args.description)
        print("Funcionalidad agregada:")
        print_feature(item)
        return 0

    if args.command == "list":
        items = store.list_features(include_done=args.all)
        if not items:
            print("No hay funcionalidades para mostrar.")
            return 0
        for item in items:
            print_feature(item)
        return 0

    if args.command == "done":
        item = store.mark_done(args.id)
        if item is None:
            print(f"No existe una funcionalidad con ID {args.id}.")
            return 1
        print("Funcionalidad marcada como completada:")
        print_feature(item)
        return 0

    if args.command == "remove":
        item = store.remove_feature(args.id)
        if item is None:
            print(f"No existe una funcionalidad con ID {args.id}.")
            return 1
        print("Funcionalidad eliminada:")
        print_feature(item)
        return 0

    parser.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
