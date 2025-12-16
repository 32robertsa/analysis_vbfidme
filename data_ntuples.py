
M1 = [0.1, 0.2, 0.5, 1., 2., 3., 5., 10., 20., 30., 40., 50., 60., 70., 80., 90., 100.]
dM = [0.1, 0.2]
ctau = [1, 10, 100]

ntuples_list = ['/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-0p11_dMchi-0p01_mZDinput-0p3_ctau-100_list_00.root', 
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-0p11_dMchi-0p01_mZDinput-0p3_ctau-10_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-0p11_dMchi-0p01_mZDinput-0p3_ctau-1_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-0p11_dMchi-0p02_mZDinput-0p3_ctau-100_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-0p11_dMchi-0p02_mZDinput-0p3_ctau-10_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-0p11_dMchi-0p02_mZDinput-0p3_ctau-1_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-0p21_dMchi-0p02_mZDinput-0p6_ctau-100_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-0p21_dMchi-0p02_mZDinput-0p6_ctau-10_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-0p21_dMchi-0p02_mZDinput-0p6_ctau-1_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-0p22_dMchi-0p04_mZDinput-0p6_ctau-100_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-0p22_dMchi-0p04_mZDinput-0p6_ctau-10_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-0p22_dMchi-0p04_mZDinput-0p6_ctau-1_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-0p53_dMchi-0p05_mZDinput-1p5_ctau-100_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-0p53_dMchi-0p05_mZDinput-1p5_ctau-10_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-0p53_dMchi-0p05_mZDinput-1p5_ctau-1_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-0p55_dMchi-0p1_mZDinput-1p5_ctau-100_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-0p55_dMchi-0p1_mZDinput-1p5_ctau-10_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-0p55_dMchi-0p1_mZDinput-1p5_ctau-1_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-105p0_dMchi-10p0_mZDinput-300p0_ctau-100_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-105p0_dMchi-10p0_mZDinput-300p0_ctau-10_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-105p0_dMchi-10p0_mZDinput-300p0_ctau-1_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-10p5_dMchi-1p0_mZDinput-30p0_ctau-100_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-10p5_dMchi-1p0_mZDinput-30p0_ctau-10_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-10p5_dMchi-1p0_mZDinput-30p0_ctau-1_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-110p0_dMchi-20p0_mZDinput-300p0_ctau-100_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-110p0_dMchi-20p0_mZDinput-300p0_ctau-10_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-110p0_dMchi-20p0_mZDinput-300p0_ctau-1_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-11p0_dMchi-2p0_mZDinput-30p0_ctau-100_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-11p0_dMchi-2p0_mZDinput-30p0_ctau-10_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-11p0_dMchi-2p0_mZDinput-30p0_ctau-1_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-1p05_dMchi-0p1_mZDinput-3p0_ctau-100_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-1p05_dMchi-0p1_mZDinput-3p0_ctau-10_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-1p05_dMchi-0p1_mZDinput-3p0_ctau-1_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-1p1_dMchi-0p2_mZDinput-3p0_ctau-100_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-1p1_dMchi-0p2_mZDinput-3p0_ctau-10_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-1p1_dMchi-0p2_mZDinput-3p0_ctau-1_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-21p0_dMchi-2p0_mZDinput-60p0_ctau-100_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-21p0_dMchi-2p0_mZDinput-60p0_ctau-10_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-21p0_dMchi-2p0_mZDinput-60p0_ctau-1_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-22p0_dMchi-4p0_mZDinput-60p0_ctau-100_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-22p0_dMchi-4p0_mZDinput-60p0_ctau-10_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-22p0_dMchi-4p0_mZDinput-60p0_ctau-1_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-2p1_dMchi-0p2_mZDinput-6p0_ctau-100_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-2p1_dMchi-0p2_mZDinput-6p0_ctau-10_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-2p1_dMchi-0p2_mZDinput-6p0_ctau-1_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-2p2_dMchi-0p4_mZDinput-6p0_ctau-100_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-2p2_dMchi-0p4_mZDinput-6p0_ctau-10_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-2p2_dMchi-0p4_mZDinput-6p0_ctau-1_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-31p5_dMchi-3p0_mZDinput-90p0_ctau-100_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-31p5_dMchi-3p0_mZDinput-90p0_ctau-10_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-31p5_dMchi-3p0_mZDinput-90p0_ctau-1_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-33p0_dMchi-6p0_mZDinput-90p0_ctau-100_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-33p0_dMchi-6p0_mZDinput-90p0_ctau-10_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-33p0_dMchi-6p0_mZDinput-90p0_ctau-1_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-3p15_dMchi-0p3_mZDinput-9p0_ctau-100_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-3p15_dMchi-0p3_mZDinput-9p0_ctau-10_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-3p15_dMchi-0p3_mZDinput-9p0_ctau-1_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-3p3_dMchi-0p6_mZDinput-9p0_ctau-100_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-3p3_dMchi-0p6_mZDinput-9p0_ctau-10_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-3p3_dMchi-0p6_mZDinput-9p0_ctau-1_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-42p0_dMchi-4p0_mZDinput-120p0_ctau-100_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-42p0_dMchi-4p0_mZDinput-120p0_ctau-10_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-42p0_dMchi-4p0_mZDinput-120p0_ctau-1_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-44p0_dMchi-8p0_mZDinput-120p0_ctau-100_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-44p0_dMchi-8p0_mZDinput-120p0_ctau-10_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-44p0_dMchi-8p0_mZDinput-120p0_ctau-1_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-52p5_dMchi-5p0_mZDinput-150p0_ctau-100_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-52p5_dMchi-5p0_mZDinput-150p0_ctau-10_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-52p5_dMchi-5p0_mZDinput-150p0_ctau-1_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-55p0_dMchi-10p0_mZDinput-150p0_ctau-100_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-55p0_dMchi-10p0_mZDinput-150p0_ctau-10_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-55p0_dMchi-10p0_mZDinput-150p0_ctau-1_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-5p25_dMchi-0p5_mZDinput-15p0_ctau-100_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-5p25_dMchi-0p5_mZDinput-15p0_ctau-10_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-5p25_dMchi-0p5_mZDinput-15p0_ctau-1_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-5p5_dMchi-1p0_mZDinput-15p0_ctau-100_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-5p5_dMchi-1p0_mZDinput-15p0_ctau-10_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-5p5_dMchi-1p0_mZDinput-15p0_ctau-1_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-63p0_dMchi-6p0_mZDinput-180p0_ctau-100_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-63p0_dMchi-6p0_mZDinput-180p0_ctau-10_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-63p0_dMchi-6p0_mZDinput-180p0_ctau-1_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-66p0_dMchi-12p0_mZDinput-180p0_ctau-100_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-66p0_dMchi-12p0_mZDinput-180p0_ctau-10_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-66p0_dMchi-12p0_mZDinput-180p0_ctau-1_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-73p5_dMchi-7p0_mZDinput-210p0_ctau-100_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-73p5_dMchi-7p0_mZDinput-210p0_ctau-10_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-73p5_dMchi-7p0_mZDinput-210p0_ctau-1_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-77p0_dMchi-14p0_mZDinput-210p0_ctau-100_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-77p0_dMchi-14p0_mZDinput-210p0_ctau-10_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-77p0_dMchi-14p0_mZDinput-210p0_ctau-1_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-84p0_dMchi-8p0_mZDinput-240p0_ctau-100_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-84p0_dMchi-8p0_mZDinput-240p0_ctau-10_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-84p0_dMchi-8p0_mZDinput-240p0_ctau-1_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-88p0_dMchi-16p0_mZDinput-240p0_ctau-100_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-88p0_dMchi-16p0_mZDinput-240p0_ctau-10_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-88p0_dMchi-16p0_mZDinput-240p0_ctau-1_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-94p5_dMchi-9p0_mZDinput-270p0_ctau-100_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-94p5_dMchi-9p0_mZDinput-270p0_ctau-10_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-94p5_dMchi-9p0_mZDinput-270p0_ctau-1_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-99p0_dMchi-18p0_mZDinput-270p0_ctau-100_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-99p0_dMchi-18p0_mZDinput-270p0_ctau-10_list_00.root',
                '/store/user/acrobert/vbfidme/mcprod/ntuples/ntuples_VBFiDMe_Mchi-99p0_dMchi-18p0_mZDinput-270p0_ctau-1_list_00.root',
                ]

ntuples_prefix = 'root://cmseos.fnal.gov//store/user/acrobert/vbfidme/mcprod/ntuples/'

ntuples = {}
for mX in M1:
    ntuples[mX] = {}
    for dmX in dM:
        ntuples[mX][dmX] = {}
        for ct in ctau:

            mChi = (mX + (1+dmX)*mX)/2
            dmChi = dmX*mX
            mZp = 3*mX

            strMchi = str(round(mChi, 2)).replace(".", "p")
            strdMchi = str(round(dmChi, 2)).replace(".", "p")
            strMZp = str(round(mZp, 1)).replace(".", "p")

            ntuples[mX][dmX][ct] = f'{ntuples_prefix}/ntuples_VBFiDMe_Mchi-{strMchi}_dMchi-{strdMchi}_mZDinput-strMZp_ctau-{ct}_list_00.root'


