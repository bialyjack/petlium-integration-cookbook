"""Keep a species selection while changing the language of a form."""

import asyncio

from petlium import PetliumError, connect, get


async def main():
    async with connect(require_key=False) as client:
        page = await get(client, "species", q="dog", lang="en")
        dog = next(
            (row for row in page["data"] if row.get("names", {}).get("en") == "Dog"),
            None,
        )
        if dog is None:
            raise PetliumError("No matching dog in the first page.")
        # In a form, use the ID selected by the user.
        selected_id = dog["id"]
        for tag, key in [
            ("pt-BR", "pt-BR"),
            ("pt-PT", "pt-PT"),
            ("zh-TW", "zh-Hant"),
            ("sr-Latn", "sr-Latn"),
        ]:
            row = await get(client, f"species/{selected_id}", lang=tag)
            if row["id"] != selected_id:
                raise PetliumError("Selection changed. Review the replacement.")
            exact = (row.get("names") or {}).get(key)
            print(selected_id, tag, row["name"], "exact" if exact else "fallback")


if __name__ == "__main__":
    asyncio.run(main())
