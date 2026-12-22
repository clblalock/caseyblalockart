# Check exactly the documents and files Jekyll selected, including during serve.
require "json"
require "open3"

Jekyll::Hooks.register :site, :post_read do |site|
  records = site.collections.fetch("artwork").docs.map do |work|
    work.data.slice("published", "approved", "glaze", "images", "copyright", "watermark")
        .merge("record" => work.relative_path)
  end
  manifest = {
    source: site.source,
    limit: site.config.fetch("artwork_max_dimension"),
    records: records,
    files: site.static_files.map { |file| file.relative_path.delete_prefix("/") }
  }
  guard = File.expand_path("../../scripts/artwork.py", __dir__)
  output, status = Open3.capture2e("python3", guard, "check", stdin_data: JSON.generate(manifest))
  raise Jekyll::Errors::FatalException, output unless status.success?

  Jekyll.logger.info "Artwork check:", output.strip
end
