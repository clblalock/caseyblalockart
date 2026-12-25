# Saving artwork photos for the website, thumbnails, Etsy, Big Cartel and Shopify

## Quick export

Follow [step 1](#step-1-start-a-new-artwork) through [step 4](#step-4-crop-for-a-destination) to set up the folders, export from Apple Photos, save a GIMP master and crop a duplicate. Then choose one route for each copy.

| Finish | Follow these steps after cropping |
| --- | --- |
| GIMP without Glaze | [5. Finish in GIMP](#step-5-finish-in-gimp) → [9. Use the finished JPEG](#step-9-use-the-finished-jpeg) |
| Python without Glaze | [6. Prepare for Python](#step-6-prepare-for-python) → [7. Finish with Python](#step-7-finish-with-python) → [9. Use the finished JPEG](#step-9-use-the-finished-jpeg) |
| Python with Glaze | [6. Prepare for Python](#step-6-prepare-for-python) → [8. Finish with Glaze](#step-8-finish-with-glaze) → [9. Use the finished JPEG](#step-9-use-the-finished-jpeg) |

## From Apple Photos to the finished JPEG

```mermaid
flowchart TD
    accTitle: From a new artwork folder to a finished JPEG
    accDescr: Follow steps 1 through 4 to set up the folders, export a TIFF, save the GIMP master and crop a copy. Finish in GIMP at step 5 or prepare for Python at step 6. From step 6, choose step 7 for a direct export or step 8 for Glaze. All routes end at step 9.
    workspace["Step 1. Start a new artwork<br/>A. Create the folders and draft<br/>B. Locate the working files"]
    photos["Step 2. Export from Apple Photos<br/>A. Select a photo<br/>B. Adjust the photo if desired<br/>C. Export a full-size TIFF"]
    master["Step 3. Save a GIMP master<br/>A. Open the TIFF in sRGB<br/>B. Save master.xcf"]
    crop["Step 4. Crop for a destination<br/>A. Choose the size and shape<br/>B. Crop a duplicate<br/>C. Choose a finish"]
    gimp["Step 5. Finish in GIMP<br/>A. Scale the copy<br/>B. Add optional text<br/>C. Export the JPEG"]
    setup["Step 6. Prepare for Python<br/>A. Save the crop as a PNG<br/>B. Set up Python once<br/>C. Select the photo and target<br/>D. Choose optional credits"]
    direct["Step 7. Finish with Python<br/>A. Export one JPEG<br/>B. Make a small thumbnail<br/>C. Make two shop JPEGs"]
    glaze["Step 8. Finish with Glaze<br/>A. Size the input PNG<br/>B. Run the Glaze app<br/>C. Convert the result to JPEG"]
    use["Step 9. Use the finished JPEG<br/>A. Website<br/>B. Small thumbnail<br/>C. Etsy<br/>D. Big Cartel<br/>E. Shopify"]

    workspace --> photos --> master --> crop
    crop -->|GIMP only| gimp
    crop -->|Python| setup
    setup -->|Without Glaze| direct
    setup -->|With Glaze| glaze
    gimp --> use
    direct --> use
    glaze --> use
```

## Step 1. Start a new artwork

### A. Create the folders and draft

From the project folder, run this command with the name of your piece. Change just `work-001` for the next one.

```sh
python3 scripts/new_artwork.py work-001
```

The script creates empty folders and an unpublished gallery draft. It leaves your existing files alone, so you can run it again to add missing folders.

### B. Locate the working files

The original stays in Photos. The script prints the full path to the new folder under `Images`. In Finder, press **Shift–Command–G** and paste that path. The gallery draft stays with the working files until you copy it into the website project in [step 9](#a-website).

```text
Images/work-001/                 Save source.tiff and master.xcf here
    work-001.md                  Gallery draft with all artwork fields
    crops/                       Full-size website.png, etsy.png and square.png
    glaze-input/                 Smaller PNGs to open in Glaze
    glaze-output/                Images returned by Glaze
    finished/                    Website JPEGs, thumbnails and shop photos

site/_artwork/work-001.md        Website copy of the completed entry
site/assets/artwork/             Shared folder for finished website JPEGs
```

Edit `PHOTO_ROOT` in [constants.py](scripts/constants.py) to choose where you save images. The current setting points to your iCloud Drive `Images` folder. The same file contains `FOLDERS`, the export sizes and the command-line options. To edit the Markdown template, change `DRAFT` in [new_artwork.py](scripts/new_artwork.py). The script fills in `{work_id}` wherever it appears in the template.

## Step 2. Export from Apple Photos

### A. Select a photo

Select a photograph. To group a session, choose **File → New Album with Selection** and give it a name like `Studio – window light`. For an unedited view, go straight to [C. Export a full-size TIFF](#c-export-a-full-size-tiff).

### B. Adjust the photo if desired

Open **Edit → Adjust**. Use **Light** to bring out the texture of pale paper or detail in dark marks. To correct a color cast, choose **White Balance → Neutral Gray** and click a neutral gray area with the eyedropper. Click **Done**.

To reuse those adjustments on pictures taken in the same light, choose **Image → Copy Edits**, select the other pictures, then choose **Image → Paste Edits**.

### C. Export a full-size TIFF

Select the photo and choose **File → Export → Export 1 Photo**. Expand **Photo Kind** and choose **TIFF**, **Full Size** and **sRGB** when available. The **16 Bit** option preserves extra tonal detail for editing. Leave out location, titles, keywords and captions.

Export to the private folder and name the file `source.tiff`. This export includes your edits. **Export Unmodified Original** gives you a separate copy of the original camera file.

Apple's guides cover [editing in Photos](https://support.apple.com/guide/photos/editing-basics-pht304c2ace6/10.0/mac/15.0) and [exporting photos](https://support.apple.com/guide/photos/pht6e157c5f/10.0/mac/15.0).

## Step 3. Save a GIMP master

### A. Open the TIFF in sRGB

Open `source.tiff` in GIMP. Choose **Convert** if GIMP offers its built-in sRGB profile. You can also use **Image → Color Management → Convert to Color Profile** for a photo in another color space. GIMP handles the [color conversion](https://docs.gimp.org/2.10/en/gimp-image-color-profile-convert.html) before Python strips the embedded profile.

### B. Save master.xcf

Choose **File → Save As** and save `master.xcf` at full size. Each new crop can start from the same master, even after you've made a small JPEG.

## Step 4. Crop for a destination

### A. Choose the size and shape

| Destination | Python target | Suggested framing | Long edge | Example output |
| --- | --- | --- | ---: | --- |
| [Website](#a-website) | `website` (default) | Free crop with the edges and signature in view | 1,000 px | 1,000 × 750 for a 4:3 photo |
| [Small thumbnail](#b-small-thumbnail) | `thumbnail` | Reuse the website or square crop | 320 px | 320 × 240 for a 4:3 photo, 320 × 320 for a square |
| [Etsy](#c-etsy) | `etsy` | Landscape 4:3 with space for thumbnails | 2,700 px | 2,700 × 2,025 |
| [Big Cartel](#d-big-cartel) | `bigcartel` | Square 1:1 with the piece centered | 1,000 px | 1,000 × 1,000 |
| [Shopify](#e-shopify) | `shopify` | The same full-size square crop | 2,048 px | 2,048 × 2,048 |

These are working presets. The [website configuration](_config.yml) sets the website size. Python preserves the crop's proportions and leaves smaller pictures at their existing size. If a square would cut off part of the work, a 4:3 crop gives you 1,000 × 750 for Big Cartel and 2,048 × 1,536 for Shopify.

### B. Crop a duplicate

Choose **Image → Duplicate** to make a working copy of the master. In GIMP, choose **Tools → Transform Tools → Crop**. For a free crop, turn **Fixed** off. For a specific shape, choose **Fixed → Aspect ratio** and enter the ratio from [part A](#a-choose-the-size-and-shape). Drag the rectangle into place and press Return.

**To reuse a crop setting**, choose **Save Tool Preset** at the bottom of Tool Options. Give it a name like `Etsy – landscape` or `Big Cartel + Shopify – square`. **Restore Tool Preset** brings back the [crop options](https://docs.gimp.org/2.10/en/gimp-tool-crop.html) for the next picture.

### C. Choose a finish

To export directly in GIMP, continue to [step 5](#step-5-finish-in-gimp). For either Python route, go to [step 6](#step-6-prepare-for-python) with the full-size crop. You can choose Glaze separately for each destination.

## Step 5. Finish in GIMP

### A. Scale the copy

For two shop sizes, duplicate the full-size square crop before scaling either copy. Choose **Image → Scale Image** and select **px**. With width and height linked, enter the destination's long edge in the larger dimension and click **Scale**. Smaller photos can stay at their current size.

### B. Add optional text

For a visible credit, use the Text tool to add a line of lettering to the scaled copy.

### C. Export the JPEG

Choose **File → Export As** and save the copy in `finished/` as `website.jpg`, `thumbnail.jpg`, `etsy.jpg`, `bigcartel.jpg` or `shopify.jpg`. Set **Quality** to **85**, keep sRGB and leave out EXIF, XMP, IPTC, comments and embedded thumbnails. Click **Export**.

Continue to [step 9](#step-9-use-the-finished-jpeg) with the finished JPEG.

## Step 6. Prepare for Python

### A. Save the crop as a PNG

For either Python route, use the cropped duplicate at its full size. Choose **Image → Mode → RGB** and **Image → Flatten Image** to combine the layers. In GIMP 2.10, choose **Image → Precision → 8-bit integer** with **Perceptual gamma (sRGB)** or **Non-linear**. In GIMP 3, look under **Image → Encoding**.

Choose **File → Export As** and save the crop in `crops/` as `website.png`, `etsy.png` or `square.png`. Big Cartel and Shopify can share `square.png`. PNG keeps the crop's pixels intact until the final JPEG export.

### B. Set up Python once

For a fresh copy of the project, open Terminal and set up the Python environment. An existing project environment works for both routes.

```sh
cd "$HOME/Documents/caseyblalockart"
/opt/miniconda3/bin/python3 -m venv .venv
.venv/bin/python3 -m pip install -r requirements.txt
```

### C. Select the photo and target

The examples below use these shortcuts in the same Terminal window. The second line reads the location of `Images` from `constants.py`. Change `work-001`, `photo` and `target` to match your piece, crop and destination. You can also drag a file from Finder into Terminal to insert its path.

```sh
cd "$HOME/Documents/caseyblalockart"
images="$(python3 -c 'from scripts.constants import PHOTO_ROOT; print(PHOTO_ROOT)')"
folder="$images/work-001"
photo="$folder/crops/website.png"
target="website"
```

### D. Choose optional credits

Add either option to the end of the indicated command. Replace `Your credit` with your preferred wording. Leaving both options off makes a copy without added credits.

| Credit | Without Glaze | With Glaze |
| --- | --- | --- |
| `--watermark "Your credit"` draws visible text in the lower right | Add to `prepare` | Add to `glaze-input` before rendering |
| `--owner "Your credit"` embeds plain ASCII text in the JPEG's EXIF copyright field | Add to `prepare` | Add to `prepare` after rendering |

Continue to [step 7](#step-7-finish-with-python) for a direct export or [step 8](#step-8-finish-with-glaze) for Glaze.

## Step 7. Finish with Python

Choose **A**, **B** or **C** for the copy you want, then go to [step 9](#step-9-use-the-finished-jpeg).

### A. Export one JPEG

Run `prepare` directly on the [full-size crop](#a-save-the-crop-as-a-png) using the [Terminal shortcuts](#c-select-the-photo-and-target). An already cropped sRGB photo works here too.

```sh
.venv/bin/python3 scripts/artwork.py prepare "$photo" "$folder/finished/$target.jpg" --target "$target"
```

For the example above, the result is `finished/website.jpg`. The script applies the camera orientation, scales the photo to fit, clears inherited metadata and writes a quality-85 JPEG. It prints the output path, dimensions and file size. For another version, use a new output name such as `"$folder/finished/website-v2.jpg"`. Omitting the output path saves a copy beside the input.

### B. Make a small thumbnail

For a quick preview, reuse the website crop to make `finished/thumbnail.jpg`. For a square preview, use `crops/square.png` in the same command.

```sh
.venv/bin/python3 scripts/artwork.py prepare "$folder/crops/website.png" \
  "$folder/finished/thumbnail.jpg" --target thumbnail
```

The thumbnail stays separate from the larger gallery photo. For the [Glaze workflow](#step-8-finish-with-glaze), set `target="thumbnail"` in the Terminal shortcuts.

### C. Make two shop JPEGs

To use the same square crop for both shops, run this loop with the full-size square PNG. Each pass starts with the same pixels.

```sh
for shop in bigcartel shopify; do
  .venv/bin/python3 scripts/artwork.py prepare "$folder/crops/square.png" \
    "$folder/finished/$shop.jpg" --target "$shop"
done
```

This gives you `finished/bigcartel.jpg` and `finished/shopify.jpg`.

## Step 8. Finish with Glaze

The [Glaze app](https://glaze.cs.uchicago.edu/downloads.html) does the processing between two Python commands. The first command makes its input. The second turns the app's output into a JPEG. Start with the [full-size crop](#a-save-the-crop-as-a-png) and the [Terminal shortcuts](#c-select-the-photo-and-target).

### A. Size the input PNG

```sh
.venv/bin/python3 scripts/artwork.py glaze-input "$photo" \
  "$folder/glaze-input/$target.png" --target "$target"
```

The website example creates **`glaze-input/website.png`**. This is a resized PNG ready to open in Glaze. To add a [visible watermark](#d-choose-optional-credits), append `--watermark "Your credit"` to the Python command above.

On a Mac with limited memory, reducing the pixel count can help. A 4,000 × 3,000 photo has 16 times as many pixels as a 1,000 × 750 copy. PNG compression changes the file size on disk while leaving that pixel count alone. For the website or shop presets, try an 800 px long edge. The thumbnail is already smaller at 320 px.

```sh
.venv/bin/python3 scripts/artwork.py glaze-input "$photo" \
  "$folder/glaze-input/$target-800.png" --target "$target" --max-side 800
```

### B. Run the Glaze app

Open Glaze and drag in the smaller PNG or click **Select**. Set the output folder to `glaze-output/`. Choose the intensity and render time, then click **Run**. The [Glaze guide](https://glaze.cs.uchicago.edu/guide.html) and [FAQ](https://glaze.cs.uchicago.edu/faq.html) explain the settings.

For the next command, name the returned image after the destination, such as `website.png`. If Glaze returned a JPEG, keep its `.jpg` extension and use that extension in the command. For another render, start from the smaller input PNG. To skip Glaze after all, [export directly from the full-size crop](#step-7-finish-with-python).

For a larger shop image, you can also run Glaze on a computer with more memory and bring the result back to the same folder. [WebGlaze](https://glaze.cs.uchicago.edu/webglaze.html) is an online alternative. It sends the smaller PNG to a third party and returns the result by email.

### C. Convert the result to JPEG

```sh
.venv/bin/python3 scripts/artwork.py prepare "$folder/glaze-output/$target.png" \
  "$folder/finished/$target-glazed.jpg" --target "$target"
```

The website example gives you **`finished/website-glazed.jpg`**. Any visible watermark from the input is already part of the image. Continue to [step 9](#step-9-use-the-finished-jpeg). For another destination, return to [step 6, part C](#c-select-the-photo-and-target) to change `target` and `photo`.

## Step 9. Use the finished JPEG

Choose the destination for this copy. Only the finished website JPEG goes into the gallery.

### A. Website

Open the draft created by [new_artwork.py](scripts/new_artwork.py), such as `Images/work-001/work-001.md`. Fill in the title, image description (`alt`) and any other details you want to share. Set `series` to `printmaking`, `drawing-painting` or `sketchbook` for a medium section. For another view, repeat the indented `image`, `alt` and `caption` lines with a different JPEG path. The first image appears in the gallery.

When the entry is ready for the gallery, copy `work-001.md` into `site/_artwork/` and the finished website JPEG into `site/assets/artwork/` as `work-001.jpg`. Create the artwork image folder if needed. Change `published: false` to `published: true` in the website copy of the Markdown file. The generated image path already matches that name.

### B. Small thumbnail

Use `finished/thumbnail.jpg` or `finished/thumbnail-glazed.jpg` for a small preview. Keep the larger website JPEG for the gallery.

### C. Etsy

Add the Etsy JPEG to the listing photos. A little background around the piece gives you room to position it in the thumbnail. You can give an unedited view its own filename and use it alongside detail shots. See [Etsy’s listing photo guide](https://help.etsy.com/hc/en-us/articles/115015663347-Requirements-and-Best-Practices-for-Images-in-Your-Etsy-Shop).

### D. Big Cartel

In **Products**, open the item and add the Big Cartel JPEG to its product images. A whole-piece view first, followed by details, gives the storefront grid a consistent look. See [Big Cartel’s product guide](https://www.bigcartel.com/resources/help/article/add-a-product).

### E. Shopify

In **Products**, open the product and drag the Shopify JPEG into **Media**. Select the image to add a short description. Shopify covers [adding product media](https://help.shopify.com/en/manual/products/product-media/add-media) and [writing alt text](https://help.shopify.com/en/manual/products/product-media/add-alt-text).

## Protection and limits

Glaze aims to make it harder for some models to imitate a visual style. Its effectiveness can change with edits, compression and new models. A smaller image shares less detail, a watermark puts a credit on the picture, and embedded metadata carries a credit in the file. People can still copy an image, crop out a watermark or remove metadata.

The site's permitted-use statement describes how people may use the work. [robots.txt](site/robots.txt) asks named crawlers to stay away while allowing ordinary indexing. Crawlers can ignore those instructions. [Deployment](DEPLOYMENT.md) explains where the file is served on GitHub Pages.
