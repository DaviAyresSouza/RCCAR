import * as T from './three.mjs'

// Glacial finish, dimensions in mm. The screen is the local RC Car capture.
function handset(screen) {
  const group = new T.Group()
  function add(geometry, material, x, y, z) {
    const mesh = new T.Mesh(geometry,material)
    mesh.position.set(x,y,z)
    group.add(mesh)
    return mesh
  }
  const surface = (color,metalness=.35,roughness=.3) =>
    new T.MeshStandardMaterial({color,metalness,roughness})
  const ice = surface(0xacc8de,.55,.32)
  const satin = surface(0xcde2ee,.37,.49)
  const trim = surface(0xe5f4ff,.87,.19)
  const black = surface(0x080c13,.26,.18)
  const glass = surface(0x091224,.68,.14)
  const rim = surface(0x45586c,.82,.24)
  const dark = new T.MeshBasicMaterial({color:0x04060a})
  const pi=Math.PI
  // Extrude around an inset outline. The curved bevels catch the strip lights.
  function panel(w,h,r,depth,bevel,material,z,x=0,y=0) {
    const shape = new T.Shape()
    for (const [i,a,b] of [[0,1,1],[1,-1,1],[2,-1,-1],[3,1,-1]]) {
      shape.absarc(a*(w/2-r),b*(h/2-r),r-bevel,i*pi/2,(i+1)*pi/2,false)
    }
    const geo = depth ? new T.ExtrudeGeometry(shape,{
      depth:depth-2*bevel,bevelEnabled:bevel>0,bevelSegments:6,
      bevelSize:bevel,bevelThickness:bevel,curveSegments:10
    }) : new T.ShapeGeometry(shape,16)
    if (!depth) {
      const {uv,position}=geo.attributes
      for (let i=0;i<uv.count;i++) uv.setXY(i,position.getX(i)/w+.5,position.getY(i)/h+.5)
    }
    geo.center()
    return add(geo,material,x,y,z)
  }
  function disc(x,y,z,r,thickness,material) {
    const m=add(new T.CylinderGeometry(r,r,thickness,64),material,x,y,z)
    m.rotation.x=pi/2
    return m
  }
  function ring(x,y,z,r,thickness,material) {
    return add(new T.TorusGeometry(r,thickness,10,64),material,x,y,z)
  }

  panel(78,163.4,13.4,8.15,1.55,ice,-.3)
  panel(76.35,161.75,12.6,1.01,.43,trim,3.68)
  panel(75.8,161.2,12.32,.82,.36,black,3.965)
  panel(72.38,157.26,10.8,0,0,new T.MeshBasicMaterial({map:screen}),4.395)
  panel(14.6,3.92,1.95,0,0,dark,4.44,0,73.3)
  disc(4.97,73.3,4.48,1.12,.05,glass)
  disc(5.17,73.5,4.52,.39,.04,rim)
  panel(9,.45,.22,0,0,dark,4.4,0,79.43)

  // Camera shelf and inset back glass.
  panel(71.6,44,10.35,3.72,1.6,ice,-5.28,0,56.2)
  panel(70.2,105,10.4,.58,.24,satin,-4.28,0,-25.45)
  const mark = new T.Shape()
  mark.moveTo(0,5.7)
  mark.bezierCurveTo(2.1,6,4.6,8.1,7.1,4.9)
  mark.bezierCurveTo(4.1,2.9,4.8,-.9,7.7,-2)
  mark.bezierCurveTo(4.5,-10.5,3.2,-7.2,0,-7.2)
  mark.bezierCurveTo(-2.8,-7.2,-3.7,-10.3,-6.9,-4.3)
  mark.bezierCurveTo(-10.3,2.4,-6.5,9.5,0,5.7)
  const leaf=new T.Shape()
  leaf.moveTo(0,6.6)
  leaf.bezierCurveTo(.05,9.2,2.4,10.9,4.1,11)
  leaf.bezierCurveTo(4.1,8.6,2.35,6.5,0,6.6)
  add(new T.ShapeGeometry([mark,leaf]),rim,0,-22,-4.59).rotation.y=pi

  const optics = surface(0x182940,.36,.15)
  const glint = new T.MeshBasicMaterial({color:0x97bdff})
  for (const [x,y] of [[23.6,66.4],[23.6,46],[5.8,56.2]]) {
    disc(x,y,-7.72,9.7,1.65,ice)
    ring(x,y,-8.46,9.35,.51,trim)
    disc(x,y,-8.95,9.13,1.27,rim)
    disc(x,y,-9.61,8.63,.43,black)
    ring(x,y,-9.8,8.42,.2,trim)
    disc(x,y,-9.91,7.97,.18,dark)
    ring(x,y,-10,6.19,.18,rim)
    disc(x,y,-10.05,5.65,.13,glass)
    ring(x,y,-10.13,4.63,.28,optics)
    disc(x,y,-10.22,3.59,.09,dark)
    disc(x,y,-10.29,2.11,.08,optics)
    disc(x-.84,y+.76,-10.36,.58,.05,glint)
    disc(x+1.28,y-.64,-10.36,.36,.05,glass)
  }
  disc(-26,67.6,-7.18,4.24,.32,trim)
  disc(-26,67.6,-7.39,3.88,.3,new T.MeshBasicMaterial({color:0xfff3d5}))
  disc(-26,56.2,-7.21,1.01,.31,rim)
  disc(-26,44.8,-7.21,4.06,.31,glass)
  ring(-26,44.8,-7.39,3.95,.12,rim)

  for (const [side,y,length] of [[-1,44,9],[-1,26,13],[-1,10,13],[1,16,19],[1,-45,17]]) {
    panel(3.9,length,1.93,.66,.22,rim,0,38.93*side,y).rotation.y=pi/2
    panel(3.44,length-.55,1.69,.72,.32,ice,0,39.28*side,y).rotation.y=pi/2
  }
  for (const side of [-1,1]) {
    for (const y of [-57,57]) {
      add(new T.BoxGeometry(.15,1.12,5.3),rim,side*39,y,-.3)
    }
    for (let i=0;i<6;i++) {
      add(new T.CylinderGeometry(.73,.73,.52,18),dark,side*(10+i*2.6),-81.51,-.23)
    }
  }
  panel(10.03,3.65,1.8,.48,.15,rim,-.22,0,-81.56).rotation.x=pi/2
  panel(9.44,3.22,1.59,.23,.09,dark,-.22,0,-81.82).rotation.x=pi/2
  add(new T.BoxGeometry(6.9,.24,.65),ice,0,-81.87,-.22)
  return group
}

// A procedural studio panorama supplies soft boxes and cool edge reflections.
function environment() {
  const canvas=document.createElement('canvas')
  canvas.width=512
  canvas.height=256
  const ctx=canvas.getContext('2d')
  const sky=ctx.createLinearGradient(0,0,0,256)
  for (const [p,color] of [[0,'#fafcff'],[.44,'#9ab9db'],[.51,'#274470'],[.74,'#6989b8'],[1,'#edf9ff']]) sky.addColorStop(p,color)
  ctx.fillStyle=sky
  ctx.fillRect(0,0,512,256)
  for (const x of [16,120,225,325,486]) {
    ctx.fillStyle='#17213a'
    ctx.fillRect(x-14,38,11,154)
    ctx.fillStyle='#ffffff'
    ctx.fillRect(x,18,28,189)
  }
  const texture=new T.CanvasTexture(canvas)
  texture.mapping=T.EquirectangularReflectionMapping
  texture.colorSpace=T.SRGBColorSpace
  return texture
}

// Smooth domain warping keeps the blue folds moving continuously across the card.
function liquid() {
  return new T.ShaderMaterial({
    depthTest:false,depthWrite:false,
    uniforms:{seconds:{value:0},aspect:{value:1}},
    vertexShader:`
      varying vec2 st;
      void main(){ st=uv; gl_Position=vec4(position.xy,0.,1.); }`,
    fragmentShader:`
      uniform float seconds,aspect;
      varying vec2 st;
      void main(){
        float t=seconds*.42;
        vec2 p=(st-.5)*vec2(aspect,1.);
        p.x+=.20*sin(p.y*4.9+t)+.12*cos(p.x*2.8-t*.76);
        p.y+=.17*cos(p.x*3.8+t*.81)+.12*sin(p.y*4.-t*.54);
        float f=3.8*p.x-5.1*p.y+.98*sin(4.2*p.y+1.4*p.x+t)+.68*cos(p.x*3.6-t);
        float band=.5+.5*cos(f+t*.86);
        float silk=.5+.5*sin(f*1.9-.85*cos(3.*p.x+t)-t*.4);
        float rim=pow(silk,13.)*smoothstep(.23,.93,band);
        float wave=.5+.5*sin(3.7*p.x+3.*p.y-t);
        vec3 c=mix(vec3(.006,.034,.115),vec3(.015,.155,.53),band);
        c=mix(c,vec3(.035,.375,1.),smoothstep(.22,1.,wave*band+.35*silk));
        c+=vec3(.07,.31,.46)*pow(band,4.)*(.36+.64*wave);
        c+=vec3(.33,.65,.76)*rim*(.32+.68*wave);
        c*=1.-.35*dot(st-.5,st-.5);
        gl_FragColor=vec4(c,1.);
      }`
  })
}

export async function phone(card) {
  const screen = await new T.TextureLoader().loadAsync(new URL('app/screen.webp',import.meta.url).href)
  const renderer = new T.WebGLRenderer({antialias:true,powerPreference:'low-power'})
  screen.colorSpace=T.SRGBColorSpace
  screen.anisotropy=Math.min(8,renderer.capabilities.getMaxAnisotropy())
  const scene = new T.Scene()
  const camera = new T.PerspectiveCamera(26,1,100,720)
  camera.position.z=410
  scene.environment=environment()
  const model=handset(screen)
  scene.add(model,new T.HemisphereLight(0xffffff,0x92baff,.96))
  for (const [x,y,z,c,i] of [[4,4,4,0xffffff,1.5],[-3,2,-3,0xbad8ff,1.35],[0,-3,-1,0x478dff,1],[-4,0,1,0xf9ffff,1.32]]) {
    const light=new T.DirectionalLight(c,i)
    light.position.set(x,y,z)
    scene.add(light)
  }
  const material=liquid()
  const backdrop=new T.Mesh(new T.PlaneGeometry(2,2),material)
  backdrop.frustumCulled=false
  backdrop.renderOrder=-100
  scene.add(backdrop)
  const canvas=renderer.domElement
  canvas.setAttribute('aria-hidden','true')
  const studio=card.querySelector('.studio')
  let current=[0,0,0,1], seconds=0, width, height
  function render(q,t) {
    current=q
    seconds=t
    material.uniforms.seconds.value=t
    model.quaternion.fromArray(q)
    // Fit the long edge to the available width when the visitor tilts sideways.
    const [x,y,z,w]=q
    const span=78*Math.abs(1-2*y*y-2*z*z)+163.4*Math.abs(2*x*y-2*z*w)+15*Math.abs(2*x*z+2*y*w)
    model.scale.setScalar(Math.min(1, .88*width*194/(height*span)))
    model.position.y=Math.sin(t*1.85)*1.65
    renderer.render(scene,camera)
  }
  function resize(){
    const cw=card.clientWidth,ch=card.clientHeight
    width=studio.clientWidth
    height=studio.clientHeight
    if(!cw||!ch||!width||!height)return
    const dpr=Math.min(2.5,Math.max(1.35,devicePixelRatio),Math.sqrt(1600000/(cw*ch)))
    renderer.setPixelRatio(dpr)
    renderer.setSize(cw,ch,false)
    material.uniforms.aspect.value=cw/ch
    camera.fov=T.MathUtils.radToDeg(2*Math.atan(97/410))
    // Render the scene across the card, with the optical axis at the studio center.
    camera.setViewOffset(width,height,-studio.offsetLeft,-studio.offsetTop,cw,ch)
    camera.updateProjectionMatrix()
    render(current,seconds)
  }
  canvas.addEventListener('webglcontextlost',()=>card.classList.remove('webgl'))
  canvas.addEventListener('webglcontextrestored',()=>{resize();card.classList.add('webgl')})
  const observer=new ResizeObserver(resize)
  observer.observe(card)
  observer.observe(studio)
  resize()
  card.prepend(canvas)
  card.classList.add('webgl')
  return render
}
