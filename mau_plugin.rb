# encoding: UTF-8
require 'sketchup.rb'
require 'extensions.rb'

module {{MODULE}}
  unless file_loaded?(__FILE__)
    ex = SketchupExtension.new('LU NAMNION - {{TEN}}', '{{SLUG}}/main')
    ex.description = '{{MO_TA}}'
    ex.version     = '1.0.0'
    ex.creator     = 'NẠP CAD 20K'
    ex.copyright   = '2026'
    Sketchup.register_extension(ex, true)
    file_loaded(__FILE__)
  end
end
