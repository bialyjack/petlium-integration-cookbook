# Keep a multilingual form in sync

A family fills in a form in Brazilian Portuguese. A colleague opens it in Portugal. Both should see the same selected species, even though its label changes from **Cachorro** to **Cão**.

## Try it without an API key

Run these commands in a shell with curl and jq. The search chooses the dog for this demo. In a form, let the user choose a result.

```sh
api=https://api.petlium.dev/v1
id=$(curl -fsS "$api/species?q=dog&lang=en" | jq -er 'first(.data[] | select(.names.en == "Dog")) | .id') || exit 1
for tag in pt-BR pt-PT sr-Latn zh-TW; do
  curl -fsS -H 'Accept-Language: pt-PT' "$api/species/$id?lang=$tag" |
    jq --arg tag "$tag" '{id, requested: $tag, name, translation: .names[if $tag == "zh-TW" then "zh-Hant" else $tag end]}'
done
```

Or run the [Python example](../examples/localization.py) from the repository root.

```sh
uv run --locked python -m examples.localization
```

## Choose the label

- Set `lang` to the form language. It overrides `Accept-Language`. To follow the browser, omit `lang` and forward the header. Petlium checks weighted preferences per record and skips entries with `q=0`.
- Display `name`. For a requested variant, the API can fall back to the base language and then English. If you need a specific translation, look for its canonical key in `names` where supplied. Identical spellings alone cannot tell you whether the translation exists.
- Use `pt-BR` or `pt-PT` for Portuguese, `sr-Cyrl` or `sr-Latn` for Serbian and `zh-Hans` or `zh-Hant` for Chinese. For example, `zh-TW` selects `zh-Hant`. See [all supported languages](https://petlium.dev/docs/api#description/languages).
- Some labels are machine translated. Profile translations vary by record. Flag missing translations for review if your form requires an exact label.

## Keep the selection

Save species and breed IDs. On a language change, request each saved ID with the new tag. Cache by ID and requested language, and discard late responses for the old language. If a record has been replaced, ask the user to confirm the new selection. Keep the existing selection on a temporary network failure.

See [species and breeds](species-and-breeds.md) for dependent fields and [SDK examples](sdks.md) for the same query in seven clients.
