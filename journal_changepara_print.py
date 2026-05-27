# NX 1953
# Journal created by zyimi on Mon May 25 16:30:37 2026 中国标准时间

#
import math
import NXOpen
def main() : 

    theSession  = NXOpen.Session.GetSession()
    workPart = theSession.Parts.Work
    displayPart = theSession.Parts.Display
    # ----------------------------------------------
    #   菜单：文件(F)->导出(E)->PDF...
    # ----------------------------------------------
    markId1 = theSession.SetUndoMark(NXOpen.Session.MarkVisibility.Invisible, "起点")
    
    printPDFBuilder1 = workPart.PlotManager.CreatePrintPdfbuilder()
    
    printPDFBuilder1.Scale = 1.0
    
    printPDFBuilder1.Colors = NXOpen.PrintPDFBuilder.Color.BlackOnWhite
    
    printPDFBuilder1.Widths = NXOpen.PrintPDFBuilder.Width.CustomThreeWidths
    
    printPDFBuilder1.Size = NXOpen.PrintPDFBuilder.SizeOption.ScaleFactor
    
    printPDFBuilder1.XDimension = 215.90000000000001
    
    printPDFBuilder1.YDimension = 279.39999999999998
    
    printPDFBuilder1.OutputText = NXOpen.PrintPDFBuilder.OutputTextOption.Polylines
    
    printPDFBuilder1.RasterImages = True
    
    theSession.SetUndoMarkName(markId1, "导出 PDF 对话框")
    
    markId2 = theSession.SetUndoMark(NXOpen.Session.MarkVisibility.Invisible, "导出 PDF")
    
    theSession.DeleteUndoMark(markId2, None)
    
    markId3 = theSession.SetUndoMark(NXOpen.Session.MarkVisibility.Invisible, "导出 PDF")
    
    printPDFBuilder1.Watermark = ""
    
    sheets1 = [NXOpen.NXObject.Null] * 1 
    sheets1[0] = NXOpen.NXObject.Null
    printPDFBuilder1.SourceBuilder.SetSheets(sheets1)
    
    printPDFBuilder1.Filename = "D:\\sdfdata\\zyimi_GE90HPTSTG1_changepara1.pdf"
    
    nXObject1 = printPDFBuilder1.Commit()
    
    theSession.DeleteUndoMark(markId3, None)
    
    theSession.SetUndoMarkName(markId1, "导出 PDF")
    
    printPDFBuilder1.Destroy()
    
    theSession.DeleteUndoMark(markId1, None)
    
    # ----------------------------------------------
    #   菜单：工具(T)->操作记录(J)->停止录制(S)
    # ----------------------------------------------
    
if __name__ == '__main__':
    main()