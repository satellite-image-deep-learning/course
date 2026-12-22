-- Run after Quarto expands shortcodes. Keep the first figure eager on each page.
local first_image = true

function Image(image)
  local attr = image.attributes
  if not first_image then attr.loading = "lazy" end
  first_image = false
  if not image.src:match("^images/") then return image end

  -- Reserve space without changing author-specified sizes or scaling a
  -- viewBox-only SVG down to the width of its internal coordinate system.
  local _, data = pandoc.mediabag.fetch(image.src)
  local ok, size = pcall(pandoc.image.size, data)
  if not ok then return image end

  local fluid_svg = image.src:match("%.svg$") and not data:match("<svg[^>]*%swidth%s*=")
  if not attr.width and not attr.height and not fluid_svg then
    attr.width = size.width .. "px"
    attr.height = size.height .. "px"
  elseif not attr.height then
    attr.width = attr.width or "100%"
    local ratio = string.format("aspect-ratio: auto %d / %d", size.width, size.height)
    attr.style = attr.style and (attr.style .. ";" .. ratio) or ratio
  end
  return image
end

-- Some browsers preload even lazy frames several screens ahead. Keep each
-- player in a template inside Quarto's responsive wrapper until it is near.
local video_script = false

function RawBlock(block)
  if block.format ~= "html" then return end
  local id = block.text:match('<iframe [^>]*src="https://www%.youtube%.com/embed/([%w_%-]+)')
  if not id then return end

  if not video_script then
    quarto.doc.include_file("after-body", "lazy-video.html")
    video_script = true
  end
  local link = '<a href="https://www.youtube.com/watch?v=' .. id .. '">Watch on YouTube</a>'
  block.text = block.text:gsub("(<iframe .-</iframe>)", function(frame)
    frame = frame:gsub("<iframe ", '<iframe loading="lazy" ')
    return link .. '<template class="youtube-player">' .. frame .. '</template>'
  end, 1)
  return block
end
