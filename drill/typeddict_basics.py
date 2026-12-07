from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END


# BasicState 자체는 클래스지만, 호출해서 만든 값(인스턴스)은 평범한 dict이다.
#
# 다른 언어(Java, TypeScript 등)는 용도별로 class, interface, enum, struct, type 같은 키워드를 따로 두는데,
# 파이썬은 새 키워드를 안 만들고 전부 class 문법 하나를 사용한다.

# 파이썬에서 class 이름(부모): 문법은 사실 "이 이름으로 블록 안의 속성들을 묶어서 부모한테 넘겨줄게, 뭘 만들지는 네가 알아서 해"라는 선언에 가깝다
# 코드가 실행되는 순간, 괄호 안에 적힌 부모 클래스의 메타클래스(Metaclass)가 그 class 블록을 넘겨받아 최종 형태를 결정한다
#
#
# 함수형 문법
# BasicState = TypedDict("BasicState", {"question": str, "answer": str})
# 키 이름이 Python 식별자로 쓸 수 없는 문자열일 때는 클래스 문법을 쓸 수 없다. 이때 함수형 문법을 사용할 수 있다.
# 클래스 문법으로는 불가능
# class Header(TypedDict):
#    content-type: str     # SyntaxError
#    class: str            # SyntaxError (예약어)
# Header = TypedDict("Header", {"content-type": str, "class": str})
#
# TypedDict는 파이썬의 일반 딕셔너리와 달리, 어떤 키가 어떤 타입의 값을 가져야 하는지 명확하게 선언할 수 있다.
# IDE·mypy가 키 오타나 타입 오류를 미리 잡아 주고 자동 완성도 지원한다.(실행 시 검사는 안함)
class BasicState(TypedDict):
    input: str
    result: str

# 위에서 정의한 State를 매개변수로 전달하면서 인스턴스 생성
# 작업 흐름을 정의하는 빌더
builder = StateGraph(BasicState)

def process_node(state: BasicState):
    return {"result": f"처리됨:{state['input']}"}


# 노드 추가
builder.add_node("process", process_node)

# 에지 추가
builder.add_edge(START, "process")
builder.add_edge("process", END)

# 실행 가능한 그래프로 변환
graph = builder.compile()

# START부터 END까지 순차적으로 노드 실행하며 상태를 업데이트 한다.
result = graph.invoke({"input:": "안녕하세요"})

# 터미널에 ASCII로 그래프 구조를 출력
graph.get_graph().print_ascii()

print(result)