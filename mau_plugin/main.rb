# encoding: UTF-8
# {{TEN}} - plugin thuộc bộ LU NAMNION
module {{MODULE}}

  # ===== VIẾT CHỨC NĂNG CỦA PLUGIN Ở ĐÂY ==================================
  def self.run
    model = Sketchup.active_model
    sel   = model.selection
    if sel.empty?
      UI.messagebox('Hãy chọn đối tượng trước.')
      return
    end

    # Hộp thoại nhập: chỉ hỏi những gì thật sự cần
    input = UI.inputbox(['Thông số 1 (mm)'], ['100'], [''], '{{TEN}}')
    return unless input

    model.start_operation('{{TEN}}', true)   # để Ctrl+Z hoàn tác 1 lần
    begin
      # TODO: code xử lý
      model.commit_operation
    rescue => e
      model.abort_operation
      UI.messagebox("Lỗi: #{e.message}")
    end
  end
  # ========================================================================

  # ===== MENU + THANH CÔNG CỤ (QUY ĐỊNH CHUNG, KHÔNG ĐỔI) ==================
  unless file_loaded?(__FILE__)
    # Menu: Extensions > LU NAMNION > {{TEN}} > ...
    sub = UI.menu('Extensions').add_submenu('LU NAMNION').add_submenu('{{TEN}}')
    sub.add_item('{{TEN}}...') { {{MODULE}}.run }

    # Thanh công cụ chung LU NAMNION, icon màu hồng
    tb  = UI::Toolbar.new('LU NAMNION')
    cmd = UI::Command.new('{{TEN}}') { {{MODULE}}.run }
    cmd.tooltip         = '{{TEN}}'
    cmd.status_bar_text = '{{MO_TA}}'
    cmd.small_icon = File.join(File.dirname(__FILE__), 'icons', 'icon_16.png')
    cmd.large_icon = File.join(File.dirname(__FILE__), 'icons', 'icon_24.png')
    tb.add_item(cmd)
    tb.restore

    file_loaded(__FILE__)
  end
end
