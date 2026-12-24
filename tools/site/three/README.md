# three.js for the 3D stage

`three.js` is [three.js](https://github.com/mrdoob/three.js) 0.188.0 in one file, with only the parts that [arm.js](../arm.js) uses. The list
of these parts is [parts.js](parts.js). The licence is MIT ([LICENSE](LICENSE)). [upstream.md](upstream.md) says what was taken.

The file is made once, by hand, and building the site needs no npm. To make it again, for example when `arm.js` needs another part, get the
package first. `vendor/` stays out of git.

```bash
curl -L --create-dirs -o vendor/three/three-0.188.0.tgz https://registry.npmjs.org/three/-/three-0.188.0.tgz && tar -xzf vendor/three/three-0.188.0.tgz -C vendor/three
```

Then bundle it with [esbuild](https://esbuild.github.io/) 0.28.2, in the wiki's folder:

```bash
npx esbuild@0.28.2 tools/site/three/parts.js --bundle --minify --format=esm --target=es2022 --legal-comments=inline --alias:three=./vendor/three/package --outfile=tools/site/three/three.js
```

It has 634 KB, and 159 KB with gzip, as GitHub Pages sends a script. After a change of the release, look at the page of a robot with a model:
three.js may change how light and shadow look.
