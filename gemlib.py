"""Pieces shared by the gem, earring and ornament scripts."""
import math

import manifold3d as mf
import numpy as np
import trimesh
from shapely.geometry import Polygon
from shapely.geometry.polygon import orient

# the hanging ring on the Santa cap, gingerbread man and tree-cake earrings
RING_R, HOLE_R = 2.2, 1.1   # earring ring: 2.2 mm hole, 1.1 mm walls
RING_Z = 1.6           # ring thickness, mm: low, so it doesn't stand above the piece
RING_BEVEL = 0.3       # chamfer round the ring's top edge, mm

# tree-cake outline, shared by the earring and the gem:
# right half of the outline, as fractions of the tree height (y = 0 at the
# trunk's foot): trunk, then four tiers, each tier's lower corner sticking out
# past the top of the tier below and dipping slightly, like the cake.
SIDE = [(0.13, 0.0), (0.13, 0.07),
        (0.43, 0.05), (0.245, 0.29),
        (0.36, 0.26), (0.185, 0.50),
        (0.29, 0.47), (0.125, 0.70),
        (0.22, 0.67), (0.0, 1.0)]


def ngon(n, r, rot=0.0, c=(0.0, 0.0)):
    return [(c[0] + r * math.cos(math.radians(rot + 360 * k / n)),
             c[1] + r * math.sin(math.radians(rot + 360 * k / n))) for k in range(n)]


def stacked(levels):
    """levels: [(polygon [(x, y)...], z), ...] -> convex hull solid."""
    pts = [(x, y, z) for poly, z in levels for x, y in poly]
    return mf.Manifold.hull_points(np.array(pts, float))


def section(p):
    """shapely polygon -> manifold CrossSection (counter-clockwise outer)."""
    p = orient(p, 1.0)
    return mf.CrossSection([list(p.exterior.coords)[:-1]]
                           + [list(i.coords)[:-1] for i in p.interiors])


def to_trimesh(solid):
    m = solid.simplify(0.002).to_mesh()
    return trimesh.Trimesh(np.asarray(m.vert_properties)[:, :3],
                           np.asarray(m.tri_verts), process=False)


def ring(px, py):
    """Ring on a teardrop tab whose foot sinks into the piece below (px, py)."""
    cy = py + HOLE_R + 0.9                 # hole edge sits 0.9 mm clear of the piece
    foot = [(px - 1.5, py - 1.0), (px + 1.5, py - 1.0)]
    b = RING_BEVEL
    pts = ([(x, y, z) for x, y in ngon(16, RING_R, 0, (px, cy)) + foot
            for z in (0.0, RING_Z - b)]
           + [(x, y, RING_Z) for x, y in ngon(16, RING_R - b, 0, (px, cy))]
           + [(x, y, RING_Z) for x, y in foot])
    tab = mf.Manifold.hull_points(np.array(pts, float))
    hole = stacked([(ngon(16, HOLE_R, 0, (px, cy)), -1.0),
                    (ngon(16, HOLE_R, 0, (px, cy)), RING_Z + 1.0)])
    return tab - hole, Polygon([(x, y) for x, y, _ in pts]).convex_hull


def write_3mf(path, bodies, name):
    """One object with a part per (mesh, part name, filament) for OrcaSlicer."""
    import zipfile
    objs, comps, cfg = [], [], []
    for i, (mesh, pname, tool) in enumerate(bodies, start=1):
        v = "".join(f'<vertex x="{x:.4f}" y="{y:.4f}" z="{z:.4f}"/>' for x, y, z in mesh.vertices)
        t = "".join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in mesh.faces)
        objs.append(f'<object id="{i}" type="model"><mesh><vertices>{v}</vertices>'
                    f'<triangles>{t}</triangles></mesh></object>')
        comps.append(f'<component objectid="{i}"/>')
        cfg.append(f'<part id="{i}" subtype="normal_part"><metadata key="name" value="{pname}"/>'
                   f'<metadata key="extruder" value="{tool}"/></part>')
    oid = len(bodies) + 1
    model = ('<?xml version="1.0" encoding="UTF-8"?>\n'
             '<model unit="millimeter" xml:lang="en-US" '
             'xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02">'
             f'<resources>{"".join(objs)}<object id="{oid}" type="model">'
             f'<components>{"".join(comps)}</components></object></resources>'
             f'<build><item objectid="{oid}"/></build></model>')
    config = ('<?xml version="1.0" encoding="UTF-8"?>\n<config>'
              f'<object id="{oid}"><metadata key="name" value="{name}"/>'
              f'<metadata key="extruder" value="{bodies[0][2]}"/>{"".join(cfg)}</object></config>')
    types = ('<?xml version="1.0" encoding="UTF-8"?>\n'
             '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
             '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
             '<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>'
             '</Types>')
    rels = ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Target="/3D/3dmodel.model" Id="rel0" '
            'Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", types)
        z.writestr("_rels/.rels", rels)
        z.writestr("3D/3dmodel.model", model)
        z.writestr("Metadata/model_settings.config", config)


def render(mesh, path, title, rgb=(0.55, 0.75, 0.95), face_rgb=None):
    """face_rgb: optional (n_faces, 3) array of per-face colours."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection

    fig = plt.figure(figsize=(8, 4), dpi=110)
    light = np.array([-0.4, -0.5, 0.8])
    light /= np.linalg.norm(light)
    shade = 0.35 + 0.65 * np.clip(mesh.face_normals @ light, 0, 1)
    base = np.asarray(face_rgb) if face_rgb is not None else np.tile(rgb, (len(shade), 1))
    colors = np.c_[base * shade[:, None], np.ones_like(shade)]
    tris = mesh.triangles - np.r_[mesh.bounds.mean(axis=0)[:2], 0]  # centre in xy
    for i, (elev, azim) in enumerate(((90, -90), (35, -60))):
        ax = fig.add_subplot(1, 2, i + 1, projection="3d")
        ax.add_collection3d(Poly3DCollection(tris, facecolors=colors,
                                             edgecolor="none"))
        r = mesh.extents.max() / 2
        ax.set_xlim(-r, r); ax.set_ylim(-r, r); ax.set_zlim(-r / 2, r / 2)
        ax.set_box_aspect((1, 1, 0.5))
        ax.view_init(elev, azim)
        ax.set_axis_off()
    fig.suptitle(title)
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)
