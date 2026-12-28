    # 3. the cloud pictures, as the dome seen from below (an even fisheye: the distance from the middle grows with the angle from the
    #    zenith, the horizon the rim, north up, east to the right): no pinch overhead as a strip of bearings would have, the same fineness
    #    all over. Outside the rim the horizon's own values carry on, so the picture's smaller sizes never darken it
    def enc_c(x):
        return np.clip(np.power(x / (x + 1.0), 1 / 2.2) * 255.0 + 0.5, 0, 255).astype(np.uint8)
    for tag, N in (('hi', 4096), ('lo', 2560)):
        A8 = np.zeros((N, N), np.uint8); C8 = np.zeros((N, N, 3), np.uint8)
        xs = (np.arange(N) + 0.5) / N - 0.5
        for r0 in range(0, N, 512):
            ys = 0.5 - (np.arange(r0, min(N, r0 + 512)) + 0.5) / N     # rows go south: the top row is north
            X_, Y_ = np.meshgrid(xs, ys)
            rr = np.hypot(X_, Y_)
            elv = np.maximum(90.0 - rr / 0.5 * 90.0, 0.0)
            azv = np.degrees(np.arctan2(X_, Y_)) % 360.0
            A8[r0:r0 + len(ys)] = np.clip(sample(a, elv, azv) * 255.0 + 0.5, 0, 255).astype(np.uint8)
            C8[r0:r0 + len(ys)] = enc_c(sample(C, elv, azv))
        pc = os.path.join(OT, 'cloud_c_%s.jpg' % tag); pa = os.path.join(OT, 'cloud_a_%s.jpg' % tag)
        Image.fromarray(C8, 'RGB').save(pc, quality=88, subsampling=0, optimize=True)
        Image.fromarray(A8, 'L').save(pa, quality=90, optimize=True)
        print('%s: %d KB, %s: %d KB (%d x %d)' % (os.path.basename(pc), os.path.getsize(pc) // 1024, os.path.basename(pa),
                                                  os.path.getsize(pa) // 1024, N, N))

