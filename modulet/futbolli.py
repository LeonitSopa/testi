import kosova as ks
import turqia as tr

print("Kosova u pavarsua ne vitin:", ks.pavarsia, ", per here te pare u pranua ne UEFA dhe FIFA ne vitin:", ks.futboll, ", ka luajtur gjithsej:", ks.lojera, "lojera, ka fituar:", ks.fitore, "lojera, ka humbur:", ks.humbje, "lojera, ka kualifikuar per:", ks.kualifikime, "kualifikime dhe eshte rankuar ne vendin:", ks.rankimi)
print("Turqia u pavarsua ne vitin:", tr.pavarsia, ", per here te pare u pranua ne UEFA dhe FIFA ne vitin:", tr.futboll, ", ka luajtur gjithsej:", tr.lojera, "lojera, ka fituar:", tr.fitore, "lojera, ka humbur:", tr.humbje, "lojera, ka kualifikuar per:", tr.kualifikime, "kualifikime dhe eshte rankuar ne vendin:", tr.rankimi)

if ks.fitore > tr.fitore:
    print("Kosova ka me shume fitore se Turqia.")

elif ks.fitore < tr.fitore:
    print("Turqia ka me shume fitore se Kosova.")

else:
    print("Kosova dhe Turqia kane te njejtat fitore.")


if ks.humbje > tr.humbje:
    print("Kosova ka me shume humbje se Turqia.")

elif ks.humbje < tr.humbje:
    print("Turqia ka me shume humbje se Kosova.")

else:
    print("Kosova dhe Turqia kane te njejtat humbje.")


if ks.lojera > tr.lojera:
    print("Kosova ka luajtur me shume se Turqia.")

elif ks.lojera < tr.lojera:
    print("Turqia ka luajtur me shume se Kosova.")

else:
    print("Kosova dhe Turqia kane luajtur te njejtat loje.")
    