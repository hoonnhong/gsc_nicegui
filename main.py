from nicegui import ui

@ui.page('/')
def main_page():
    # 화면 중앙에 정렬
    with ui.column().classes('w-full items-center justify-center h-screen'):
        ui.label('경남산청의료복지사회적협동조합').classes('text-h3 m-4')
        ui.label('Hello World!').classes('text-h1 text-blue')
        ui.label('GitHub과 Hugging Face가 연결되었습니다.').classes('text-subtitle1 text-grey')

# 허깅페이스 필수 설정 (host와 port가 중요합니다)
ui.run(host='0.0.0.0', port=7860, title="GSC App First Step")