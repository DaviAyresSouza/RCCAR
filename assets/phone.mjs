import * as T from './three.mjs'

export async function phone(host) {
  const scene = new T.Scene()
  const camera = new T.PerspectiveCamera(26,1,.1,50)
  camera.position.z=10
  const renderer=new T.WebGLRenderer({alpha:true,antialias:true,powerPreference:'low-power'})
  renderer.setPixelRatio(Math.min(window.devicePixelRatio,2))
  const model=new T.Group()
  scene.add(model)
  const tex=new T.TextureLoader()
  const [screen,brand]=await Promise.all(['app/screen.webp','app/phone-logo.svg'].map(file=>tex.loadAsync(new URL(file,import.meta.url).href)))
  for(const map of [screen,brand]){
    map.colorSpace=T.SRGBColorSpace
    map.anisotropy=renderer.capabilities.getMaxAnisotropy()
  }
  const finish=(color,metalness=.38,roughness=.29)=>new T.MeshStandardMaterial({color,metalness,roughness})
  const metal=finish(0xadc0d6,.73,.24), glass=finish(0x060a13), sapphire=finish(0x143564,.55,.24)
  function mesh(geo,mat,x,y,z){
    const obj=new T.Mesh(geo,mat)
    obj.position.set(x,y,z)
    model.add(obj)
    return obj
  }
  function plate(w,h,r,d,mat,z,x=0,y=0){
    const shape=new T.Shape()
    for(const [i,a,b] of [[0,1,1],[1,-1,1],[2,-1,-1],[3,1,-1]])
      shape.absarc(a*(w/2-r),b*(h/2-r),r,i*Math.PI/2,(i+1)*Math.PI/2,false)
    const geo=d ? new T.ExtrudeGeometry(shape,{depth:d,bevelSegments:5,bevelSize:.012,bevelThickness:.012,curveSegments:12}) : new T.ShapeGeometry(shape,16)
    const {uv,position}=geo.attributes
    for(let i=0;i<uv.count;i++)uv.setXY(i,position.getX(i)/w+.5,position.getY(i)/h+.5)
    return mesh(geo,mat,x,y,z-d/2)
  }
  plate(1.78,3.77,.295,.17,metal,0)
  plate(1.756,3.746,.285,.015,glass,.098)
  plate(1.678,3.668,.245,0,new T.MeshBasicMaterial({map:screen}),.119)
  plate(.46,.113,.056,0,new T.MeshBasicMaterial({color:0x030509}),.121,0,1.716)
  plate(1.75,3.74,.28,.01,sapphire,-.1)
  const logo=mesh(new T.PlaneGeometry(.92,.37),new T.MeshBasicMaterial({map:brand,transparent:true}),0,0,-.12)
  logo.rotation.y=Math.PI
  plate(.85,.88,.205,.068,finish(0x284576),-.15,.37,1.345)
  function lens(x,y,r,z,mat,depth=.034){
    const part=mesh(new T.CylinderGeometry(r,r,depth,60),mat,x,y,z)
    part.rotation.x=Math.PI/2
  }
  for(const [x,y] of [[.58,1.55],[.58,1.14],[.197,1.345]]){
    lens(x,y,.196,-.206,metal)
    lens(x,y,.173,-.222,glass)
    lens(x,y,.119,-.225,finish(0x11213d,.5,.12))
    lens(x,y,.079,-.23,glass)
    lens(x+.03,y+.026,.023,-.236,finish(0x6a91be))
  }
  lens(.19,1.637,.072,-.196,finish(0xffefd8))
  lens(.19,1.057,.067,-.196,glass)
  for(const [x,y,h] of [[-.9,.91,.26],[-.9,.52,.26],[.9,.54,.45]])
    plate(.09,h,.04,.025,metal,0,x,y).rotation.y=Math.PI/2
  scene.add(new T.HemisphereLight(0xffffff,0x93beff,1.55))
  for(const [x,y,z,c,i] of [[4,4,4,0xffffff,2.1],[-3,2,-3,0xbad8ff,3],[0,-3,-1,0x478dff,2],[-4,0,1,0xf9ffff,2.4]]){
    const light=new T.DirectionalLight(c,i)
    light.position.set(x,y,z)
    scene.add(light)
  }
  const canvas=renderer.domElement
  canvas.setAttribute('aria-hidden','true')
  let angle=0
  function render(a){
    angle=a
    model.rotation.set(-.078,a*Math.PI/180,-.125,'ZXY')
    renderer.render(scene,camera)
  }
  function resize(){
    const w=host.clientWidth,h=host.clientHeight
    if(!w||!h)return
    renderer.setSize(w,h,false)
    camera.aspect=w/h
    camera.updateProjectionMatrix()
    render(angle)
  }
  new ResizeObserver(resize).observe(host)
  resize()
  host.append(canvas)
  host.classList.add('webgl')
  return render
}
