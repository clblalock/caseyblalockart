# Saving artwork photos for the website, Etsy, Big Cartel and Shopify

[Print the one-page checklist](PHOTO_CHECKLIST.pdf) at **100%** on 8 × 10-inch paper or centered on US Letter.

**For most photos, finish in GIMP or run one Python command.** Glaze, visible watermarks and copyright credits are independent choices for each image. You can skip all three. No sign-off, processing log or checksum is needed.

## Quick export

1. Keep the original and a backup outside the website folder. Make a private folder for the piece in Finder. In [Apple Photos](#2-use-apple-photos-for-the-full-size-version), choose **File → Export → Export 1 Photo**. Pick **TIFF**, **Full Size** and **sRGB** if offered. For Etsy, reserve one unedited view before making any adjustments.
2. Open the TIFF in [GIMP](#3-save-a-gimp-master-and-three-reusable-crop-settings), convert to sRGB if needed, save the full-size **.xcf**, then choose **Image → Duplicate**. Crop the duplicate. Keep all edges for the website. Try a landscape 4:3 crop for Etsy and one square crop for both Big Cartel and Shopify. See the [size chart](#choose-a-destination).
3. Choose **one** finish below. If you want Glaze for this photo, skip both finishes and use the [optional Glaze workflow](#optional-glaze-workflow) before making the JPEG.

### Finish in GIMP without Terminal

- On the duplicate choose **Image → Scale Image**. Select **px** and keep the chain between width and height linked. Type the long-edge size into the larger dimension. Use **1000** for the website or Big Cartel, **2700** for Etsy or **2048** for Shopify. Press Tab and check that the other dimension changes automatically. Click **Scale**. If the image is already smaller, skip scaling.
- Choose **File → Export As**, enter a name like `work-001.jpg` and click **Export**. Set **Quality** to **85**. Keep sRGB. Uncheck EXIF, XMP, IPTC and thumbnail options and clear any comment. Click **Export** again. Keep the master at its original size. Use a distinct name per shop, such as `work-001-bigcartel.jpg` or `work-001-shopify.jpg`. For both square sizes, make two copies of the full-size crop with **Image → Duplicate** before scaling either one.
- That's your finished JPEG. Go to [using the image](#7-use-the-finished-jpeg).

### Finish with Python instead

The script handles size, orientation, metadata cleanup and JPEG quality. Export the cropped GIMP duplicate as a full-size, flattened sRGB PNG such as `work-001.png` in your private folder. If you already have a cropped sRGB photo, you can use it directly.

Open Terminal. Run the first line once per window. For the second line, type through `prepare`, add a space, drag your file from Finder into Terminal and press Return. The example assumes a file in your private ArtPhotos folder. See [setup](#once-on-this-mac) if needed.

```sh
cd "$HOME/Documents/caseyblalockart"
.venv/bin/python3 scripts/artwork.py prepare ~/Private/ArtPhotos/work-001.png
```

Look beside your source file for **`work-001-website.jpg`**. Nothing is uploaded or overwritten. If the name is taken, move the previous export or give a new output path after the input. For example, to make a second version, add `~/Private/ArtPhotos/work-001-v2.jpg` after the PNG path.

Optional settings go at the end of the second line before you press Return.

- Choose a shop by adding `--target etsy`, `--target bigcartel` or `--target shopify`. Use the full-size crop each time. Keep `bigcartel` lowercase with no space.
- Add `--watermark "Your credit"` for visible text in the lower right. Replace the example text.
- Add `--owner "Your credit"` for embedded copyright. Use plain ASCII text such as English letters and spaces.

**One crop, two shop JPEGs.** To make Big Cartel and Shopify copies together, save your square PNG as `work-001.png` in `~/Private/ArtPhotos/` or change the second line to your actual file. Paste the whole box into Terminal once.

```sh
cd "$HOME/Documents/caseyblalockart"
photo="$HOME/Private/ArtPhotos/work-001.png"
for shop in bigcartel shopify; do
  .venv/bin/python3 scripts/artwork.py prepare "$photo" --target "$shop"
done
```

This makes `work-001-bigcartel.jpg` and `work-001-shopify.jpg` beside the PNG. For a visible credit on both, add `--watermark "Your credit"` after `"$shop"` on the Python line. For Glaze, use the separate [optional workflow](#optional-glaze-workflow) for each size instead.

**Done.** Jump to [using the image](#7-use-the-finished-jpeg). The detailed steps below are available when you need them.

### Choose a destination

| Destination | Python target | Long edge | Suggested crop and resulting size |
| --- | --- | --- | --- |
| [Website](#website) | `website` (default) | 1,000 px | Free crop. Include all edges. A 4:3 photo becomes 1,000 × 750. |
| [Etsy](#etsy) | `etsy` | 2,700 px | Landscape 4:3 → 2,700 × 2,025. Allow room for thumbnail crops. |
| [Big Cartel](#big-cartel) | `bigcartel` | 1,000 px | Square 1:1 → 1,000 × 1,000. Keep main photos consistent across the shop. |
| [Shopify](#shopify) | `shopify` | 2,048 px | Square 1:1 → 2,048 × 2,048. Keep details sharp for zooming. |

These are working presets for web and product photos. All four use sRGB JPEG at quality 85. Keep shop previews outside the website repository and separate from print masters or customer downloads. The [site configuration](_config.yml) controls only the website size.

**A square crop is optional.** Take the photo from far enough back to keep the entire piece and a little background inside the square. If it cuts off the artwork, keep the natural proportions. Python never crops, stretches or enlarges. For example, an uncropped 4:3 photo becomes 1,000 × 750 for Big Cartel and 2,048 × 1,536 for Shopify. Start with at least 2,048 × 2,048 pixels after cropping to reach both square sizes.

**Before editing for Etsy**, set aside one fresh photograph of the actual item against a real background. For most items Etsy requires one unedited view. In Photos, select and export that view without applying adjustments. In GIMP, limit it to cropping, resizing and file conversion. Etsy allows a watermark and specifically permits Glaze if it leaves the item's appearance unchanged. If the result distorts the piece, stop. Use the normal corrections below for other photos, keeping color, condition and scale accurate. [Etsy explains the rules and exceptions by item type](https://help.etsy.com/hc/en-us/articles/44297885802647-How-Do-Etsy-s-Listing-Image-Requirements-Apply-to-My-Listings).

Etsy [recommends at least 2,000 pixels in both directions](https://help.etsy.com/hc/en-us/articles/115015663347-Requirements-and-Best-Practices-for-Images-in-Your-Etsy-Shop). The 4:3 shape and 2,700 px setting are our choices. Etsy also [discourages watermarks for features and off-site ads](https://help.etsy.com/hc/en-us/articles/360000338427-How-to-Protect-Listing-Images). Choose whether to include one on each export.

## Optional Glaze workflow

Use this route for any image you want to process with Glaze. The [printable shortcut](PHOTO_CHECKLIST.pdf) saves a PNG next to the source, such as `work-001-shopify-glaze-input.png`. The detailed steps here use separate folders. Choose one approach per image. If you already have a full-size GIMP master, set up the folder in step 1, then open your master and start with **Image → Duplicate** in step 3. Try one small website image first on the 8 GB M2.

1. [Set up the folders](#1-set-up-a-private-workspace) for this view and destination.
2. [Export the TIFF from Photos](#2-use-apple-photos-for-the-full-size-version).
3. [Crop a copy in GIMP](#3-save-a-gimp-master-and-three-reusable-crop-settings).
4. [Resize and optionally watermark the PNG](#4-make-the-small-png-before-glaze).
5. [Run Glaze](#5-run-glaze-once-per-picture) or see [troubleshooting](#if-glaze-still-fails).
6. [Convert the result to JPEG](#6-make-the-jpeg-after-glaze).

## 1. Set up a private workspace

Confirm you own the photograph and artwork or have permission to use both. Keep the source, rights notes and a second backup in private storage. Check who can access your Photos library, synced folders and backups.

**Keep all originals, scans, drafts, processing records and intermediate files outside this repository**, even ignored directories, Git history and issue attachments. A repository can expose files that Jekyll never displays. Never put a raster photo in `site/assets/design/`. Its SVGs are reviewed decorative graphics.

### Once on this Mac

Open **Terminal** with Command–Space, type `Terminal` and press Return. Copy the lines inside a box together, paste with Command–V and press Return. Wait for the prompt to come back. If you see an error, stop and check it before running the next box.

**If Python is already set up here, skip to [the session box](#for-each-photograph-and-destination).** On a fresh checkout, run the following once. The first line goes to the website folder. The second uses the newer Python installed on this Mac. On another Mac, use a Python 3.10 or newer installation in its place.

```sh
cd "$HOME/Documents/caseyblalockart"
/opt/miniconda3/bin/python3 -m venv .venv
.venv/bin/python3 -m pip install -r requirements.txt
```

No Ruby or website server is needed to process a photograph.

### For each photograph and destination

Use this box every time you start or reopen Terminal. Change just the first three lines. Give each view its own short name, like `work-001-front` or `work-001-detail`. Use lowercase letters, digits and hyphens. Set `target` to `website`, `etsy`, `bigcartel` or `shopify`. Use the same target throughout a Glaze run. For a credit, replace `Rights holder` with the text to display using plain English letters, spaces and digits. To skip credits, leave the variable alone and omit the optional flags in steps 4 and 6.

```sh
photo="work-001-front"
target="website"
owner="Rights holder"
cd "$HOME/Documents/caseyblalockart"
master="$HOME/Private/ArtPhotos/$photo"
job="$master/$target"
mkdir -p "$job/to-glaze" "$job/from-glaze" "$job/finished"
echo "$job"
```

Keep this Terminal window open. The names `$master` and `$job` are shortcuts that last for this session. In Finder press **Shift–Command–G**, paste the path printed by the last line and press Return. **Command–Up Arrow** takes you up to the master folder. In **Finder → Settings → Advanced**, turn on **Show all filename extensions** so you can see the file types.

Here is what you will have when you finish the first photo. The Terminal setup box creates the folders. The files appear as you work.

```text
~/Private/ArtPhotos/work-001-front/
    source.tiff                 full-size export from Photos
    master.xcf                  editable GIMP project
    website/
        gimp.png                cropped, still full size
        to-glaze/work-001-front-website.png   small input for Glaze
        from-glaze/             only the finished output returned by Glaze
        finished/work-001-front-website.jpg   final web copy
    etsy/                       same folders for the Etsy version
    bigcartel/                  same folders for Big Cartel
    shopify/                    same folders for Shopify
```

For the same source, repeat the box with each new target and reuse `master.xcf`. If the Etsy unedited view needs a different source, give it its own name, such as `work-001-real`. Never overwrite a master with a smaller copy.

## 2. Use Apple Photos for the full-size version

These menus are for **Photos on Mac** (the successor to iPhoto). Start with even light, a clean background and the camera facing the work straight on. If glare hides paint or the picture is blurry, retake it. Leave extra space around items for shop thumbnails.

1. In Photos, select the picture. Choose **File → New Album with Selection** if available, or create an album with **File → New Album** and drag the photo into it. Name it for the session, such as `Studio – window light`. An album helps find pictures again. Keep a separate backup.
2. **For the reserved Etsy view, skip to step 5.** For other views, double-click a photo and click **Edit → Adjust**. Start with one representative photo from the session.
3. Expand **Light**. Move the slider a little if the photo looks dark or washed out. Check that pale paper still shows texture and dark marks remain distinct. If a known neutral area looks yellow or blue, open **White Balance**, choose **Neutral Gray** if offered and click the eyedropper on a genuinely neutral gray area. If unsure, leave it alone. Avoid filters, heavy saturation or removing marks on the piece. Hold **M** to compare with the original. Use **Command–Z** to undo. Click **Done**.
4. **Reuse this session's adjustments.** Select the edited photo and choose **Image → Copy Edits**. If asked, choose only the adjustments you want and click **Copy**. Command-click other photos taken in the same light, excluding the unedited Etsy view. Choose **Image → Paste Edits**. Check each one against the artwork. Start a new reference photo when lighting changes. [Apple's editing guide](https://support.apple.com/guide/photos/editing-basics-pht304c2ace6/10.0/mac/15.0)
5. Select just the photo you're saving. Choose **File → Export → Export 1 Photo**. Click the arrow beside **Photo Kind** to expand the settings. Use the following recipe every time. **Export Unmodified Original** is useful for a separate camera-file backup, but leaves out your edits.

| Photos export setting | Choose |
| --- | --- |
| Photo Kind | **TIFF**. It avoids another round of lossy compression. Keep the camera original, whether HEIC, JPEG or RAW. |
| 16 Bit | Check it if offered to keep more tonal precision for editing. If GIMP runs short of memory, try an 8-bit TIFF at the same full size. |
| Size | **Full Size**. Do the small copy later. |
| Color Profile | **sRGB** if available. This tells screens how to interpret the colors. If unavailable, keep the embedded profile and convert in GIMP. |
| Include | Clear location, title, keywords and caption options when shown. |
| File Name / Subfolder Format | **Use File Name** and **None**. |

Click **Export**, choose the master folder and click **Export** again. In Finder select the TIFF, press Return and rename the part before the extension to `source`. Both `.tif` and `.tiff` are fine. [Apple's export guide](https://support.apple.com/guide/photos/pht6e157c5f/10.0/mac/15.0)

## 3. Save a GIMP master and three reusable crop settings

These are **GIMP 2.10** menus. **Save** keeps an editable project. **Export** makes a separate picture that other apps can read.

1. **File → Open** the TIFF. If GIMP offers to convert the embedded color profile to built-in sRGB, click **Convert**. Otherwise check **Image → Color Management → Convert to Color Profile**. If already sRGB, cancel. Otherwise choose GIMP's built-in sRGB and convert. [Converting profiles](https://docs.gimp.org/2.10/en/gimp-image-color-profile-convert.html)
2. Choose **File → Save As** and save `master.xcf` next to the TIFF. Leave this project full size and uncropped. Choose **Image → Duplicate**. Work on the duplicate. Each time you need a new version, open the master and duplicate again.
3. Select **Tools → Transform Tools → Crop**. Find **Tool Options** under the toolbox or via **Windows → Dockable Dialogs → Tool Options**. Leave **Current layer only** and **Allow growing** off. Set up the appropriate row below.

| Preset name | Crop setting | What to keep |
| --- | --- | --- |
| `Website – free` | Uncheck **Fixed**. | All edges and the signature. Make details as separate photos. |
| `Etsy – landscape` | Check **Fixed**, choose **Aspect ratio**, enter `4:3` and select landscape. | Center the whole item with spare background on every side. If it doesn't fit, use a wider shot. |
| `Big Cartel + Shopify – square` | Check **Fixed**, choose **Aspect ratio**, enter `1:1`. | Keep the entire piece centered with a little background. Reuse the full-size crop for both shops. |

4. **Save each setting once.** At the bottom of Tool Options hover over the buttons to find **Save Tool Preset**, choose a new preset and enter the name above. Next time pick **Restore Tool Preset** and the name. Verify **Fixed** and the ratio. Drag a rectangle over the picture, drag its middle to reposition, then press Return. Command–Z undoes a bad crop. A [tool preset](https://docs.gimp.org/2.10/en/gimp-tools-presets.html) remembers the [crop options](https://docs.gimp.org/2.10/en/gimp-tool-crop.html). **File → Create Template** saves [settings for a new blank image](https://docs.gimp.org/2.10/en/gimp-file-create-template.html), so you can skip that command.
5. On the duplicate only, choose **Image → Mode → RGB**, then **Image → Flatten Image** if available. Flattening combines layers into one opaque picture. Check for unexpected borders. In **Image → Precision** choose **8-bit integer** and **Perceptual gamma (sRGB)** or **Non-linear**. Leave dithering at its default. In GIMP 3 look under **Image → Encoding**. [GIMP precision settings](https://docs.gimp.org/2.10/en/gimp-image-precision.html)
6. **File → Export As**. Choose the current destination folder (`website`, `etsy`, `bigcartel` or `shopify`) and enter `gimp.png`. Click **Export**. Leave PNG compression at its default. Keep the sRGB profile and disable EXIF, XMP, IPTC, comment and thumbnail options where offered. Click **Export** again. PNG keeps the pixels intact. Do not add text yet.
7. Open the exported PNG in Preview and check the crop. Once satisfied, close the GIMP duplicate without saving over the master. Quit GIMP and Photos with **Command–Q** to free memory.

## 4. Make the small PNG before Glaze

**For no watermark**, remove `--watermark "$owner"` from either command below. Keep `--max-side 800` when trying the smaller version.

In the same Terminal window, check the folder and credit in the first line of output. If either is wrong, repeat the setup box in step 1 first.

```sh
echo "$job  |  $owner"
```

```sh
.venv/bin/python3 scripts/artwork.py glaze-input "$job/gimp.png" \
  "$job/to-glaze/$photo-$target.png" --target "$target" --watermark "$owner"
```

Open the new PNG in `to-glaze`. If you added a watermark, check the white lettering in the lower right. If it hides a signature, go back to the crop and allow more space. The script keeps the proportions, never enlarges, strips inherited metadata and reports the pixel dimensions and storage size. It expects sRGB colors from GIMP. **This file has no Glaze protection yet.**

**Why the numbers matter on an 8 GB Mac**

- Pixels (px) tell you how much image data the app has to work on. A 4,000 × 3,000 photograph has 12 million pixels. A 1,000 × 750 copy has 750,000, one sixteenth as many. Check dimensions in Preview with **Tools → Show Inspector**.
- Megabytes (MB) describe the file on disk. Compressing a PNG harder or lowering JPEG quality can shrink the file without reducing the number of pixels Glaze must unpack. Leave print resolution (DPI or PPI) alone.
- Glaze also needs memory for its models. A smaller photo can help, but cannot guarantee a successful run. Start with the website size. If that fails during rendering, try **one** smaller copy from the same GIMP export.

```sh
.venv/bin/python3 scripts/artwork.py glaze-input "$job/gimp.png" \
  "$job/to-glaze/$photo-$target-800.png" --target "$target" --watermark "$owner" --max-side 800
```

This creates a new file with an 800 px long edge at most. You can use it for a smaller website version if it looks good. **For Etsy, Big Cartel and Shopify, use 800 px as a test.** Use the larger shop PNG on a more capable machine or through the optional service below. Enlarging the test file won't restore detail.

## 5. Run Glaze once per picture

The [Glaze user guide](https://glaze.cs.uchicago.edu/guide.html) recommends resizing and watermarking first. The [project FAQ](https://glaze.cs.uchicago.edu/faq.html) recommends PNG input and allows conversion after processing. For this optional route, make the final JPEG after Glaze. Never run an already processed result through Glaze again.

### Try locally on the M2

1. Under **Apple menu → About This Mac**, check for macOS 13 or newer. On the [official downloads page](https://glaze.cs.uchicago.edu/downloads.html) choose **macOS – Apple CPUs** for M2. If that version is already installed, use it. The first launch needs a stable internet connection and about 4 GB of additional disk space for downloads. This is separate from RAM.
2. Save your other work. Quit large apps, including browsers, Photos and GIMP. If the Mac has been struggling, restart and open just Glaze. You can use Finder to locate the files even after Terminal closes.
3. In Glaze click **Select** or drag in **one** PNG from `to-glaze`. Choose the matching **`from-glaze`** folder for output so a same-named result cannot replace the input. Start with an empty output folder.
4. Start with the recommended/default intensity. Choose the shortest render setting for a first trial if a choice is available. This limits waiting time and may give weaker protection. It doesn't guarantee lower memory use. If the trial works, try a longer render for the final version if practical, always starting with the input PNG and saving each attempt separately.
5. Click **Run**. A preview is insufficient. Wait for completion. Check for a warning or `error.txt` in the output folder. Open the actual result and compare it with the input. Reject blank images, heavy artifacts, incorrect color or a failed protection check.

### If Glaze still fails

| What happened | What to do |
| --- | --- |
| App fails to open or download its models | Check the Apple CPU build, macOS, connection and free disk space. A smaller picture won't fix a failure before a picture is loaded. |
| Memory warning, crash or a Mac that becomes unresponsive | Save work, stop the run if possible and quit other apps. Try the 800 px file once. If it still fails, move to a fallback. |
| Render finishes with a protection warning | Read the error, retry from the original input PNG with a higher intensity or longer render, then inspect again. |
| A smaller image works but a larger shop image fails | Keep the smaller result for its own destination. Process the larger shop PNG elsewhere. |

**Private fallback:** Run desktop Glaze on a trusted computer with more memory. Transfer just the small PNG privately and bring the result and settings back. Keep the original and TIFF on your own storage.

**Optional external fallback:** [WebGlaze instructions and account invitations](https://glaze.cs.uchicago.edu/webglaze.html) describe the University of Chicago service. This sends an unpublished image to a third party and returns it by email. Only use it if you approve that transfer and the email storage. With an account, sign in, choose the matching `to-glaze` PNG, enter a private email address, choose intensity and submit. Save the returned attachment in `from-glaze`. Never upload the master. If you still want Glaze for this photo, keep it private until processing succeeds. If you decide to skip Glaze, use the [quick export](#quick-export) from your original crop. A failed run or preview does not count as Glaze processing.

## 6. Make the JPEG after Glaze

1. Match the returned file to the input and the successful run. Keep the original returned file in `from-glaze`. In Finder select it, press Return and rename just its base name to `result`. Keep the actual extension. If the file is a JPEG, use its actual name in the command below. Changing an extension doesn't convert a file.
2. If Terminal was closed, repeat the **For each photograph and destination** box in step 1 with the same three values. Use the successful result. Omit `--owner "$owner"` if you do not want an embedded credit.

```sh
.venv/bin/python3 scripts/artwork.py prepare "$job/from-glaze/result.png" \
  "$job/finished/$photo-$target.jpg" --target "$target" --owner "$owner"
```

Find the new JPEG in `finished`. It uses quality 85 and removes inherited metadata. If you added a watermark in step 4, it is already visible. Keep the returned Glaze file privately in case you want another export. For a different crop or size, go back to the master.

**Common Terminal messages**

- **No such file or directory** — Repeat the step 1 session box. Check the folder and spelling in Finder, including `.png` versus `.jpg` and accidental double extensions. If `.venv/bin/python3` is missing, run the one-time setup.
- **File exists** — Python refuses to overwrite. Move the previous attempt into a separate private folder labeled with the date, keeping the input and output together. Then retry with an empty destination.
- **Export a flattened RGB PNG** — Return to the GIMP duplicate, check RGB and Flatten Image, and export a fresh PNG.
- **Watermark too large** — Use shorter visible text or leave off `--watermark`.

## 7. Use the finished JPEG

Open the JPEG in Preview to spot a bad crop, color shift, unwanted reflection or incorrect credit. Choose the copy for the intended destination.

### Etsy

Use the Etsy-sized JPEG in the listing photo section. Include the reserved view when required. Use the thumbnail tool to check square, portrait and landscape crops. Etsy [notes possible upload problems over 1 MB](https://help.etsy.com/hc/en-us/articles/115015663347-Requirements-and-Best-Practices-for-Images-in-Your-Etsy-Shop), especially on slow connections. Try a stable connection first. Keep Etsy copies outside the website folder.

### Big Cartel

In **Products**, open the item and add `work-001-bigcartel.jpg` to its product images. Put the whole piece first, followed by details. Check both the storefront grid and the product view on a phone. If a thumbnail clips an edge, allow more room around the piece in the GIMP crop.

[Big Cartel’s product guide](https://www.bigcartel.com/resources/help/article/add-a-product) suggests roughly 1,000 px wide and accepts JPEGs up to 10 MB. It also recommends PNG for image quality. We use JPEG for a consistent photo workflow. The [theme guidance](https://www.bigcartel.com/resources/help/article/faq) emphasizes a consistent size and orientation. Our square preset meets the width recommendation. Portrait copies can be narrower.

### Shopify

In Shopify admin, go to **Products**, open the product, then use **Upload new** or drag `work-001-shopify.jpg` into **Media**. If other media are already present, use the add button. Put the full view first, then your details. Select each image to add short, descriptive alt text. Check the collection grid, product page and zoomed view. [Shopify’s upload steps](https://help.shopify.com/en/manual/products/product-media/add-media) and [alt text instructions](https://help.shopify.com/en/manual/products/product-media/add-alt-text) cover these controls.

[Shopify’s product media guide](https://help.shopify.com/en/manual/products/product-media/product-media-types) recommends 2,048 × 2,048 px for square photos and a consistent shape for featured images. Keep each file under 20 MB. If the image looks soft, go back to the full-size crop. Enlarging the Big Cartel JPEG will lose detail.

### Website

1. Copy just the finished website JPEG into `site/assets/artwork/`. Create the folder if needed. Use lowercase letters, digits, hyphens or underscores and the `.jpg` extension. For this example name it `work-001.jpg`.
2. To add a new work to the gallery, create `site/_artwork/work-001.md` with the text below. Replace the example title and description. The first image appears in the gallery. If you're replacing a JPEG at the same path, you can skip this step and just update the alt text if the view changed.

```yaml
---
title: "Replace with the artwork title"
images:
  - image: /assets/artwork/work-001.jpg
    alt: "Describe the artwork for someone who cannot see it."
---
```

3. To place the work in a medium section, add `series: printmaking`, `series: drawing-painting` or `series: sketchbook` above `images:`. The [full example](site/_artwork/example.md) includes optional fields such as artist, year, dimensions, copyright and captions. If you copy it, remove `published: false` when ready to include the piece. While drafting, keep the JPEG outside the repository.
4. [Preview locally](README.md) to see the work in the gallery. The site checks image paths, alt text, dimensions, JPEG format and unexpected metadata automatically. Each website JPEG needs a matching gallery entry. For a withdrawal, remove the JPEG, hide or remove the entry and update links together. Previous public copies may remain accessible.

## Protection and limits

- Glaze is a deterrent against some uses of visual style. Its effectiveness may change. Compression, edits or future models may affect protection. It cannot stop scraping, copying or training, and does not protect writing. A smaller file limits reproduction detail, yet remains copyable. Watermarks can be removed or cropped. Metadata can be stripped. Preserve the final files when deploying and turn off automatic image transformations.
- The draft policy describes permitted use. It cannot physically prevent copying. Text stays selectable, links work, images have alternatives and browser context menus remain available.
- `site/robots.txt` asks named crawlers to stay away while permitting ordinary indexing. Some bots have multiple purposes, and user agents can change or ignore directives. Review the list periodically against providers’ policies, including [OpenAI’s crawler documentation](https://platform.openai.com/docs/bots). Serve the file from the [host root](https://developers.google.com/search/docs/crawling-indexing/robots/create-robots-txt). See [Deployment](DEPLOYMENT.md) for project sites.
- A future custom domain can use a service such as Cloudflare to rate-limit scraping and filter bots before traffic reaches Pages. Keep credentials off the site. Test false positives, accessibility and alternate origin URLs. Such a service cannot control copies already obtained or access through a public repository.
