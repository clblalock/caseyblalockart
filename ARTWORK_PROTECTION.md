# Saving artwork photos for the website, thumbnails, Etsy, Big Cartel and Shopify

## Quick export

[Create a folder and draft](#start-a-new-artwork), then [export the full-size photo from Apple Photos](#start-in-apple-photos). Save an [editable copy in GIMP](#make-a-reusable-gimp-master), then crop a duplicate for the [website or shop](#choose-a-destination). **Choose Glaze separately for each copy.** A visible watermark and an embedded copyright credit are independent choices on either route.

- **Without Glaze**, [export a JPEG in GIMP](#finish-in-gimp) or [run `prepare` on the crop](#finish-with-python).
- **With Glaze**, [make a smaller PNG, run the Glaze app, then run `prepare` on the result](#optional-glaze-workflow).

## Start a new artwork

From the project folder, run this command with the name of your piece. Change just `work-001` for the next one.

```sh
python3 scripts/new_artwork.py work-001
```

The script creates these empty folders and an unpublished gallery draft. It leaves your existing files alone, so you can run it again to add missing folders.

```text
~/Private/ArtPhotos/work-001/    Save source.tiff and master.xcf here
    crops/                       Full-size website.png, etsy.png and square.png
    glaze-input/                 Smaller PNGs to open in Glaze
    glaze-output/                Images returned by Glaze
    finished/                    Website JPEGs, thumbnails and shop photos

site/_artwork/work-001.md        Gallery draft with all artwork fields
site/assets/artwork/             Shared folder for finished website JPEGs
```

To change the defaults, edit `PHOTO_ROOT`, `FOLDERS` or `DRAFT` at the top of [new_artwork.py](scripts/new_artwork.py). The script fills in `{work_id}` wherever it appears in the template.

## From Apple Photos to the finished JPEG

```mermaid
flowchart TD
    accTitle: From Apple Photos to a website or shop JPEG
    accDescr: Export a full-size TIFF, save a GIMP master and crop a duplicate. Without Glaze, export directly in GIMP or use prepare on the crop. With Glaze, size a PNG with glaze-input, process it in the Glaze app and use prepare on the returned image.
    photos["Choose a picture in Apple Photos<br/>Optionally adjust light and white balance"]
    photos --> tiff["Export a full-size TIFF<br/>Choose sRGB when available"]
    tiff --> master["Open in GIMP and convert to sRGB if needed<br/>Save the full-size master.xcf"]
    master --> crop["Duplicate the master and crop for the destination<br/>Free, landscape or square"]
    crop --> choice{"Use Glaze for this copy?"}

    choice -->|No| finish{"Finish in GIMP or Python?"}
    finish -->|GIMP| scale["Scale the duplicate to the target size<br/>Optionally add visible text"]
    scale --> export["Export as JPEG at quality 85"]
    finish -->|Python| plain["Export the full-size crop<br/>as a flattened RGB PNG"]
    plain --> direct["Run prepare on the crop<br/>Resize and optionally add credits"]

    choice -->|Yes| source["Export the full-size crop<br/>as a flattened RGB PNG"]
    source --> input["Run glaze-input for the target size<br/>Optionally add a visible watermark"]
    input --> app["Open the smaller PNG in Glaze<br/>Choose intensity and render time, then run"]
    app --> result["Save the Glaze result in a separate folder"]
    result --> convert["Run prepare on the Glaze result<br/>Optionally embed a copyright credit"]

    export --> jpeg["Finished JPEG for this destination"]
    direct --> jpeg
    convert --> jpeg
    jpeg --> web["Website<br/>Gallery image and alt text"]
    jpeg --> thumb["Small thumbnail<br/>Preview up to 320 px"]
    jpeg --> shop["Etsy, Big Cartel or Shopify<br/>Product photo"]
```

The original stays in Photos. The examples use a private Finder folder, `~/Private/ArtPhotos/work-001/`, for the TIFF, GIMP project, crops and exports. Only the finished website JPEG goes into the [gallery](#website). The shop copies stay with the private files until you use them in a listing.

## Start in Apple Photos

1. Select a photograph. To group a session, choose **File → New Album with Selection** and give it a name like `Studio – window light`.
2. For an unedited view, skip to step 4. For edits, open **Edit → Adjust**. Use **Light** to bring out the texture of pale paper or detail in dark marks. To correct a color cast, choose **White Balance → Neutral Gray** and click a neutral gray area with the eyedropper. Click **Done**.
3. To reuse those adjustments on pictures taken in the same light, choose **Image → Copy Edits**, select the other pictures, then choose **Image → Paste Edits**.
4. Select the photo and choose **File → Export → Export 1 Photo**. Expand **Photo Kind** and choose **TIFF**, **Full Size** and **sRGB** when available. The **16 Bit** option preserves extra tonal detail for editing. Leave out location, titles, keywords and captions.
5. Export to the private folder and name the file `source.tiff`. This export includes your edits. **Export Unmodified Original** gives you a separate copy of the original camera file.

Apple's guides cover [editing in Photos](https://support.apple.com/guide/photos/editing-basics-pht304c2ace6/10.0/mac/15.0) and [exporting photos](https://support.apple.com/guide/photos/pht6e157c5f/10.0/mac/15.0).

## Make a reusable GIMP master

Open `source.tiff` in GIMP. Choose **Convert** if GIMP offers its built-in sRGB profile. You can also use **Image → Color Management → Convert to Color Profile** for a photo in another color space. GIMP handles the [color conversion](https://docs.gimp.org/2.10/en/gimp-image-color-profile-convert.html) before Python strips the embedded profile.

Choose **File → Save As** and save `master.xcf` at full size. Use **Image → Duplicate** to make a working copy. Each new crop can start from the same master, even after you've made a small JPEG.

### Choose a destination

In GIMP, choose **Tools → Transform Tools → Crop**. For a free crop, turn **Fixed** off. For a specific shape, choose **Fixed → Aspect ratio** and enter the ratio below. Drag the rectangle into place and press Return.

| Destination | Python target | Suggested framing | Long edge | Example output |
| --- | --- | --- | ---: | --- |
| [Website](#website) | `website` (default) | Free crop with the edges and signature in view | 1,000 px | 1,000 × 750 for a 4:3 photo |
| [Small thumbnail](#small-thumbnail) | `thumbnail` | Reuse the website or square crop | 320 px | 320 × 240 for a 4:3 photo, 320 × 320 for a square |
| [Etsy](#etsy) | `etsy` | Landscape 4:3 with space for thumbnails | 2,700 px | 2,700 × 2,025 |
| [Big Cartel](#big-cartel) | `bigcartel` | Square 1:1 with the piece centered | 1,000 px | 1,000 × 1,000 |
| [Shopify](#shopify) | `shopify` | The same full-size square crop | 2,048 px | 2,048 × 2,048 |

These are working presets. The [website configuration](_config.yml) sets the website size. Python preserves the crop's proportions and leaves smaller pictures at their existing size. If a square would cut off part of the work, a 4:3 crop gives you 1,000 × 750 for Big Cartel and 2,048 × 1,536 for Shopify.

**To reuse a crop setting**, choose **Save Tool Preset** at the bottom of Tool Options. Give it a name like `Etsy – landscape` or `Big Cartel + Shopify – square`. **Restore Tool Preset** brings back the [crop options](https://docs.gimp.org/2.10/en/gimp-tool-crop.html) for the next picture.

### Finish in GIMP

This route goes straight from the cropped duplicate to a JPEG without Glaze or Terminal.

1. Choose **Image → Scale Image** and select **px**. With width and height linked, enter the destination's long edge in the larger dimension and click **Scale**. Smaller photos can stay at their current size.
2. For a visible credit, use the Text tool to add a line of lettering to the scaled copy.
3. Choose **File → Export As** and save the copy in `finished/` as `website.jpg`, `thumbnail.jpg`, `etsy.jpg`, `bigcartel.jpg` or `shopify.jpg`. Set **Quality** to **85**, keep sRGB and leave out EXIF, XMP, IPTC, comments and embedded thumbnails. Click **Export**.

For two shop sizes, duplicate the full-size square crop before scaling either copy. Both JPEGs are ready for [their destinations](#use-the-finished-jpeg).

### Save a crop for Python

For either Python route, use the cropped duplicate at its full size. Choose **Image → Mode → RGB** and **Image → Flatten Image** to combine the layers. In GIMP 2.10, choose **Image → Precision → 8-bit integer** with **Perceptual gamma (sRGB)** or **Non-linear**. In GIMP 3, look under **Image → Encoding**.

Choose **File → Export As** and save the crop in `crops/` as `website.png`, `etsy.png` or `square.png`. Big Cartel and Shopify can share `square.png`. PNG keeps the crop's pixels intact until the final JPEG export.

### Once on this Mac

For a fresh copy of the project, open Terminal and set up the Python environment. An existing project environment works for both routes.

```sh
cd "$HOME/Documents/caseyblalockart"
/opt/miniconda3/bin/python3 -m venv .venv
.venv/bin/python3 -m pip install -r requirements.txt
```

### Choose the photo and target in Terminal

The examples below use these shortcuts in the same Terminal window. Change `folder`, `photo` and `target` to match the crop and destination. You can also drag a file from Finder into Terminal to insert its path.

```sh
cd "$HOME/Documents/caseyblalockart"
folder="$HOME/Private/ArtPhotos/work-001"
photo="$folder/crops/website.png"
target="website"
```

## Finish with Python

**Without Glaze**, run `prepare` directly on the [full-size crop](#save-a-crop-for-python) using the [Terminal shortcuts](#choose-the-photo-and-target-in-terminal). An already cropped sRGB photo works here too.

```sh
.venv/bin/python3 scripts/artwork.py prepare "$photo" "$folder/finished/$target.jpg" --target "$target"
```

For the example above, the result is `finished/website.jpg`. The script applies the camera orientation, scales the photo to fit, clears inherited metadata and writes a quality-85 JPEG. It prints the output path, dimensions and file size. For another version, use a new output name such as `"$folder/finished/website-v2.jpg"`. Omitting the output path saves a copy beside the input.

### Small thumbnail

For a quick preview, reuse the website crop to make `finished/thumbnail.jpg`. For a square preview, use `crops/square.png` in the same command.

```sh
.venv/bin/python3 scripts/artwork.py prepare "$folder/crops/website.png" \
  "$folder/finished/thumbnail.jpg" --target thumbnail
```

The thumbnail stays separate from the larger gallery photo. For the [Glaze workflow](#optional-glaze-workflow), set `target="thumbnail"` in the Terminal shortcuts.

### One crop, two shop JPEGs

To use the same square crop for both shops, run this loop with the full-size square PNG. Each pass starts with the same pixels.

```sh
for shop in bigcartel shopify; do
  .venv/bin/python3 scripts/artwork.py prepare "$folder/crops/square.png" \
    "$folder/finished/$shop.jpg" --target "$shop"
done
```

This gives you `finished/bigcartel.jpg` and `finished/shopify.jpg`.

## Optional Glaze workflow

The [Glaze app](https://glaze.cs.uchicago.edu/downloads.html) does the processing between two Python commands. The first command makes its input. The second turns the app's output into a JPEG. Start with the [full-size crop](#save-a-crop-for-python) and the [Terminal shortcuts](#choose-the-photo-and-target-in-terminal).

### 1. Size the PNG before Glaze

```sh
.venv/bin/python3 scripts/artwork.py glaze-input "$photo" \
  "$folder/glaze-input/$target.png" --target "$target"
```

The website example creates **`glaze-input/website.png`**. This is a resized PNG ready to open in Glaze. To add a [visible watermark](#optional-credits), append `--watermark "Your credit"` to the Python command above.

On a Mac with limited memory, reducing the pixel count can help. A 4,000 × 3,000 photo has 16 times as many pixels as a 1,000 × 750 copy. PNG compression changes the file size on disk while leaving that pixel count alone. For the website or shop presets, try an 800 px long edge. The thumbnail is already smaller at 320 px.

```sh
.venv/bin/python3 scripts/artwork.py glaze-input "$photo" \
  "$folder/glaze-input/$target-800.png" --target "$target" --max-side 800
```

### 2. Process the smaller PNG in Glaze

Open Glaze and drag in the smaller PNG or click **Select**. Set the output folder to `glaze-output/`. Choose the intensity and render time, then click **Run**. The [Glaze guide](https://glaze.cs.uchicago.edu/guide.html) and [FAQ](https://glaze.cs.uchicago.edu/faq.html) explain the settings.

For the next command, name the returned image after the destination, such as `website.png`. If Glaze returned a JPEG, keep its `.jpg` extension and use that extension in the command. For another render, start from the smaller input PNG. To skip Glaze after all, [export directly from the full-size crop](#finish-with-python).

For a larger shop image, you can also run Glaze on a computer with more memory and bring the result back to the same folder. [WebGlaze](https://glaze.cs.uchicago.edu/webglaze.html) is an online alternative. It sends the smaller PNG to a third party and returns the result by email.

### 3. Make the JPEG from the Glaze result

```sh
.venv/bin/python3 scripts/artwork.py prepare "$folder/glaze-output/$target.png" \
  "$folder/finished/$target-glazed.jpg" --target "$target"
```

The website example gives you **`finished/website-glazed.jpg`**. Any visible watermark from the input is already part of the image. For another destination, change `target` and `photo` and start again from the full-size crop.

## Optional credits

Add either option to the end of the indicated command. Replace `Your credit` with your preferred wording. Leaving both options off makes a copy without added credits.

| Credit | Without Glaze | With Glaze |
| --- | --- | --- |
| `--watermark "Your credit"` draws visible text in the lower right | Add to `prepare` | Add to `glaze-input` before rendering |
| `--owner "Your credit"` embeds plain ASCII text in the JPEG's EXIF copyright field | Add to `prepare` | Add to `prepare` after rendering |

## Use the finished JPEG

### Website

Open the draft created by [new_artwork.py](scripts/new_artwork.py), such as `site/_artwork/work-001.md`. Fill in the title, image description (`alt`) and any other details you want to share. Set `series` to `printmaking`, `drawing-painting` or `sketchbook` for a medium section. For another view, repeat the indented `image`, `alt` and `caption` lines with a different JPEG path. The first image appears in the gallery.

When the entry is ready for the gallery, copy your chosen website JPEG into `site/assets/artwork/` as `work-001.jpg` and change `published: false` to `published: true` in the draft. The generated image path already matches that name.

### Etsy

Add the Etsy JPEG to the listing photos. A little background around the piece gives you room to position it in the thumbnail. You can give an unedited view its own filename and use it alongside detail shots. See [Etsy’s listing photo guide](https://help.etsy.com/hc/en-us/articles/115015663347-Requirements-and-Best-Practices-for-Images-in-Your-Etsy-Shop).

### Big Cartel

In **Products**, open the item and add the Big Cartel JPEG to its product images. A whole-piece view first, followed by details, gives the storefront grid a consistent look. See [Big Cartel’s product guide](https://www.bigcartel.com/resources/help/article/add-a-product).

### Shopify

In **Products**, open the product and drag the Shopify JPEG into **Media**. Select the image to add a short description. Shopify covers [adding product media](https://help.shopify.com/en/manual/products/product-media/add-media) and [writing alt text](https://help.shopify.com/en/manual/products/product-media/add-alt-text).

## Protection and limits

Glaze aims to make it harder for some models to imitate a visual style. Its effectiveness can change with edits, compression and new models. A smaller image shares less detail, a watermark puts a credit on the picture, and embedded metadata carries a credit in the file. People can still copy an image, crop out a watermark or remove metadata.

The site's permitted-use statement describes how people may use the work. [robots.txt](site/robots.txt) asks named crawlers to stay away while allowing ordinary indexing. Crawlers can ignore those instructions. [Deployment](DEPLOYMENT.md) explains where the file is served on GitHub Pages.
