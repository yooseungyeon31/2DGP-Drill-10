# 게임 내의 객제들의 생성과 소멸을 관리하는 모듈입니다.


#world [0]: 0레이어
#world [1]: 1레이어

world = [[], [], [], []] # 게임 내의 모든 객체를 담는 리스트입니다.

def add_object(o,depth = 0):
    """게임 세계에 객체를 추가합니다."""
    world[depth].append(o)

#게임 월드에 객체 리스트를 추가하는 함수
def add_objects(ol, depth =0): #add_objects([ball,ball2])
     world[depth]+=ol

def remove_object(o):
    for layer in world:
        if o in layer:
            layer.remove(o)
            return

    raise Exception("월드에 존재하지 않는 객체를 삭제하려고 합니다.")

def update():
 #게임 세계의 모든 객체를 업데이트합니다.
    for layer in world:
        for o in layer:
            o.update()

def render():
    """게임 세계의 모든 객체를 그립니다."""
    #피코투디 외에 독립적인 함수들이라 clear_canvas()와 update_canvas()는 여기서 호출하지 않습니다.
    for layer  in world:
        for o in layer:
            o.draw()




