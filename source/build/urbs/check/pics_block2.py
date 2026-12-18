    # 3. the cloud pictures, as the dome seen from below (an even fisheye: the distance from the middle grows with the angle from the
    #    zenith, the horizon the rim, north up, east to the right): no pinch overhead as a strip of bearings would have, the same fineness
    #    all over. Just outside the rim the horizon's own values carry on a few pixels (so the smaller sizes never darken it), then nothing.
    #    The faint veils of haze that lie away from any solid cloud are let go: carried by the wind they read as soft blurs; the clouds
    #    keep their ragged edges, which lie near their cores
    def enc_c(x):
        return np.clip(np.power(x / (x + 1.0), 1 / 2.2) * 255.0 + 0.5, 0, 255).astype(np.uint8)

    def box(img, r):                                      # a box blur of radius r along both axes (cumulative sums)
        for ax in (0, 1):
            c = np.cumsum(np.pad(img, [(r + 1, r) if i == ax else (0, 0) for i in range(img.ndim)], mode='edge'), axis=ax)
            sl_hi = [slice(None)] * img.ndim; sl_lo = [slice(None)] * img.ndim
            sl_hi[ax] = slice(2 * r + 1, None); sl_lo[ax] = slice(0, -(2 * r + 1))
            img = (c[tuple(sl_hi)] - c[tuple(sl_lo)]) / (2 * r + 1)
        return img
    for tag, N in (('hi', 4096), ('lo', 2560)):
        Af = np.zeros((N, N), np.float32); Cf = np.zeros((N, N, 3), np.float32)
        xs = (np.arange(N) + 0.5) / N - 0.5
        for r0 in range(0, N, 512):
            ys = 0.5 - (np.arange(r0, min(N, r0 + 512)) + 0.5) / N     # rows go south: the top row is north
            X_, Y_ = np.meshgrid(xs, ys)
            rr = np.hypot(X_, Y_)
            elv = np.maximum(90.0 - rr / 0.5 * 90.0, 0.0)
            azv = np.degrees(np.arctan2(X_, Y_)) % 360.0
            inside = (rr < 0.5 + 8.0 / N)[..., None]
            Af[r0:r0 + len(ys)] = sample(a, elv, azv) * inside[..., 0]
            Cf[r0:r0 + len(ys)] = sample(C, elv, azv) * inside
        ppd = N / 180.0                                   # pixels to the degree
        core = (Af > 0.3).astype(np.float32)
        r = max(1, int(round(0.5 * ppd)))
        prox = box(box(box(core, r), r), r)               # near a solid cloud: within about 1.5 degrees
        keep = np.clip(prox / 0.12, 0, 1)
        dense = np.clip((Af - 0.08) / 0.17, 0, 1); dense = dense * dense * (3 - 2 * dense)
        k = np.maximum(keep, dense)
        A2 = Af * k
        lost = ((Af > 0.02) & (A2 < 0.02)).sum() / max(1, (Af > 0.02).sum())
        Cf *= k[..., None]
        pc = os.path.join(OT, 'cloud_c_%s.jpg' % tag); pa = os.path.join(OT, 'cloud_a_%s.jpg' % tag)
        Image.fromarray(enc_c(Cf), 'RGB').save(pc, quality=88, subsampling=0, optimize=True)
        Image.fromarray(np.clip(A2 * 255.0 + 0.5, 0, 255).astype(np.uint8), 'L').save(pa, quality=90, optimize=True)
        print('%s: %d KB, %s: %d KB (%d x %d); veils let go: %.0f%% of what had any cover' % (
            os.path.basename(pc), os.path.getsize(pc) // 1024, os.path.basename(pa), os.path.getsize(pa) // 1024, N, N, 100 * lost))
        if tag == 'hi':
            prev = Image.fromarray((np.sqrt(np.clip(A2, 0, 1)) * 255).astype(np.uint8)).resize((900, 900), Image.LANCZOS)
            prev.save(os.path.join(OB, 'cover_preview.png'))

