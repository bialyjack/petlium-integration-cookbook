# Search for a species with the official SDKs

All seven server clients make the same request as the [REST quickstart](../docs/authentication.md). Search for `dog`, request Polish names with `lang=pl` and return up to five matches. Compare the stable IDs across languages.

## Before you start

Choose one client below. Each example uses **Petlium SDK 0.2.0**. Run the install command in your application directory. The [release archives](https://github.com/bialyjack/petlium-sdk/releases) include SHA-256 checksums.

The SDKs default to `https://api.petlium.dev` and work without a key. Optionally set `PETLIUM_API_KEY` on your server for partner limits and usage tracking. To call the API without an SDK, see the [direct HTTP examples](../README.md#search-for-a-species-in-your-language).

## TypeScript

[Install the TypeScript SDK](https://github.com/bialyjack/petlium-sdk/tree/typescript/v0.2.0/typescript) · Node.js 20+ (ESM)

```sh
npm install petlium@0.2.0
```

If npm has not indexed the version yet, install the same archive from GitHub Releases.

```sh
npm install https://github.com/bialyjack/petlium-sdk/releases/download/typescript/v0.2.0/petlium-0.2.0.tgz
```

```ts
import { Petlium } from "petlium";

const client = new Petlium();
const page = await client.listSpecies({
  q: "dog",
  lang: "pl",
  limit: 5,
});

for (const { id, name } of page.data) {
  console.log(id, name);
}
```

## Go

[Install the Go SDK](https://github.com/bialyjack/petlium-sdk/tree/go/v0.2.0/go) · Go 1.17+

```sh
go get github.com/bialyjack/petlium-sdk/go@v0.2.0
```

```go
package main

import (
    "context"
    "fmt"
    "log"

    "github.com/bialyjack/petlium-sdk/go"
)

func main() {
    client, err := petlium.FromEnv()
    if err != nil { log.Fatal(err) }
    page, err := client.ListSpecies(context.Background(), petlium.Filters{
        "q": "dog", "lang": "pl", "limit": "5",
    })
    if err != nil { log.Fatal(err) }
    for _, species := range page.Data {
        if species.Name != nil { fmt.Println(species.ID, *species.Name) }
    }
}
```

## Rust

[Install the Rust SDK](https://github.com/bialyjack/petlium-sdk/tree/rust/v0.2.0/rust) · Stable Rust (2024 edition)

```sh
cargo add petlium@=0.2.0
```

```rust
fn main() -> Result<(), petlium::Error> {
    let client = petlium::Client::from_env()?;
    let page = client.list_species(&[("q", "dog"), ("lang", "pl"), ("limit", "5")])?;
    for species in page.data {
        println!("{} {:?}", species.id, species.name);
    }
    Ok(())
}
```

## Python

[Install the Python SDK](https://github.com/bialyjack/petlium-sdk/tree/python/v0.2.0/python) · Python 3.11+

```sh
python -m pip install petlium==0.2.0
```

Run this example in your application directory with a separate virtual environment. From the cookbook root, the local `petlium.py` helper can shadow the installed SDK.

```python
from petlium import Client

client = Client()
page = client.list_species(q="dog", lang="pl", limit=5)
for species in page["data"]:
    print(species["id"], species["name"])
```

## PHP

[Install the PHP SDK](https://github.com/bialyjack/petlium-sdk/tree/php/v0.2.0/php) · PHP 8.1+ with cURL

```sh
composer require petlium/sdk:0.2.0
```

If Packagist has not indexed the tag yet, register the official PHP repository in your project and retry the install.

```sh
composer config repositories.petlium vcs https://github.com/bialyjack/petlium-sdk-php
composer require petlium/sdk:0.2.0
```

Once Packagist lists the release, remove the extra repository with `composer config --unset repositories.petlium`.

```php
<?php
require 'vendor/autoload.php';

$client = new Petlium\Client();
$page = $client->listSpecies(['q' => 'dog', 'lang' => 'pl', 'limit' => 5]);
foreach ($page['data'] as $species) {
    echo $species['id'], ' ', $species['name'], PHP_EOL;
}
```

## Ruby

[Install the Ruby SDK](https://github.com/bialyjack/petlium-sdk/tree/ruby/v0.2.0/ruby) · Ruby 3.1+

```sh
gem install petlium -v 0.2.0
```

```ruby
require "petlium"

client = Petlium::Client.new
page = client.list_species(q: "dog", lang: "pl", limit: 5)
page["data"].each { |species| p species.values_at("id", "name") }
```

## Java

[Install the Java SDK](https://github.com/bialyjack/petlium-sdk/tree/java/v0.2.0/java) · JDK 17+ with Maven

```xml
<dependency>
  <groupId>dev.petlium</groupId>
  <artifactId>petlium</artifactId>
  <version>0.2.0</version>
</dependency>
```

```java
import dev.petlium.Client;
import java.util.Map;

class Search {
    public static void main(String[] args) throws Exception {
        var client = new Client();
        var page = client.listSpecies(Map.of("q", "dog", "lang", "pl", "limit", "5"));
        for (var species : page.data()) {
            System.out.println(species.id() + " " + species.name());
        }
    }
}
```

## Continue with a selected species

Store the selected ID. Display the translated name when present. A species without a name can still have a valid ID. Check `has_breeds` before showing a breed selector.

In TypeScript, pass the ID selected in the form to this server-side function. It fetches one page at a time. Pass the returned `next_cursor` on the next call with the same species and filters. Stop when it is null.

```ts
import { Petlium } from "petlium";

const client = new Petlium();

export function loadBreeds(speciesId: string, cursor?: string) {
  return client.listBreeds(speciesId, { lang: "pl", limit: 20, cursor });
}
```

For [animal profiles](animal-profiles.md), choose the method for the requested dataset. In TypeScript, call `client.listEyeColors({ breed_id: breedId, lang: "pl" })`. In Python, Ruby and Rust use `list_eye_colors`, in Go use `ListEyeColors`, and in PHP and Java use `listEyeColors`. The recipe lists the method names and return fields.

For [animal colors](animal-colors.md), use `client.listAnimalColors({ breed_id: breedId, category: "coat", strict: true })` in TypeScript. The Python, Ruby and Rust method is `list_animal_colors`, Go uses `ListAnimalColors`, and PHP and Java use `listAnimalColors`.

For [blood groups](blood-groups.md), call `client.listBloodGroups(speciesId, { classification: "clinical" })`. Keep the catalog metadata even when the data array is empty. For [taxonomy](taxonomy.md), pass a linked taxon ID from `species.taxa` to `client.getTaxon`.

See [pagination and identity](pagination.md) for merged IDs and [authentication](../docs/authentication.md) for HTTP errors. On a 429, wait for the number of seconds in `Retry-After` before sending another request.

See [regional variants and fallback](localization.md) to check for an exact label and keep the selection when switching languages.
