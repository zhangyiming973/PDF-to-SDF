# NX 1953
# Journal created by zyimi on Mon May 25 16:24:39 2026 中国标准时间

#
import math
import NXOpen
import NXOpen.Preferences
def main() : 

    theSession  = NXOpen.Session.GetSession()
    workPart = theSession.Parts.Work
    displayPart = theSession.Parts.Display
    # ----------------------------------------------
    #   菜单：工具(T)->表达式(X)...
    # ----------------------------------------------
    theSession.Preferences.Modeling.UpdatePending = False
    
    markId1 = theSession.SetUndoMark(NXOpen.Session.MarkVisibility.Visible, "起点")
    
    theSession.SetUndoMarkName(markId1, "表达式 对话框")
    
    markId2 = theSession.SetUndoMark(NXOpen.Session.MarkVisibility.Invisible, "Edit Expression")
    
    expression1 = workPart.Expressions.FindObject("angle_web_deg")
    unit1 = workPart.UnitCollection.FindObject("Degrees")
    workPart.Expressions.EditExpressionWithUnits(expression1, unit1, "3.2")
    
    markId3 = theSession.SetUndoMark(NXOpen.Session.MarkVisibility.Invisible, "Edit Expression")
    
    expression2 = workPart.Expressions.FindObject("r_bore2_mm")
    unit2 = workPart.UnitCollection.FindObject("MilliMeter")
    workPart.Expressions.EditExpressionWithUnits(expression2, unit2, "126")
    
    markId4 = theSession.SetUndoMark(NXOpen.Session.MarkVisibility.Invisible, "Edit Expression")
    
    expression3 = workPart.Expressions.FindObject("r_outer2_mm")
    workPart.Expressions.EditExpressionWithUnits(expression3, unit2, "328")
    
    markId5 = theSession.SetUndoMark(NXOpen.Session.MarkVisibility.Invisible, "Edit Expression")
    
    expression4 = workPart.Expressions.FindObject("r_trans_bore_web_mm")
    workPart.Expressions.EditExpressionWithUnits(expression4, unit2, "90")
    
    markId6 = theSession.SetUndoMark(NXOpen.Session.MarkVisibility.Invisible, "Edit Expression")
    
    expression5 = workPart.Expressions.FindObject("z_min")
    workPart.Expressions.EditExpressionWithUnits(expression5, unit2, "8")
    
    markId7 = theSession.SetUndoMark(NXOpen.Session.MarkVisibility.Invisible, "表达式")
    
    markId8 = theSession.SetUndoMark(NXOpen.Session.MarkVisibility.Invisible, "Make Up to Date")
    
    objects1 = [NXOpen.NXObject.Null] * 5 
    objects1[0] = expression3
    objects1[1] = expression5
    objects1[2] = expression2
    objects1[3] = expression1
    objects1[4] = expression4
    theSession.UpdateManager.MakeUpToDate(objects1, markId8)
    
    markId9 = theSession.SetUndoMark(NXOpen.Session.MarkVisibility.Invisible, "NX update")
    
    nErrs1 = theSession.UpdateManager.DoUpdate(markId9)
    
    theSession.DeleteUndoMark(markId9, "NX update")
    
    theSession.DeleteUndoMark(markId8, None)
    
    theSession.DeleteUndoMark(markId7, None)
    
    theSession.SetUndoMarkName(markId1, "表达式")
    
    markId10 = theSession.SetUndoMark(NXOpen.Session.MarkVisibility.Visible, "Start")
    
    theSession.SetUndoMarkName(markId10, "表达式 对话框")
    
    # ----------------------------------------------
    #   对话开始 表达式
    # ----------------------------------------------
    markId11 = theSession.SetUndoMark(NXOpen.Session.MarkVisibility.Invisible, "表达式")
    
    theSession.DeleteUndoMark(markId11, None)
    
    markId12 = theSession.SetUndoMark(NXOpen.Session.MarkVisibility.Invisible, "表达式")
    
    markId13 = theSession.SetUndoMark(NXOpen.Session.MarkVisibility.Invisible, "Make Up to Date")
    
    markId14 = theSession.SetUndoMark(NXOpen.Session.MarkVisibility.Invisible, "NX update")
    
    nErrs2 = theSession.UpdateManager.DoUpdate(markId14)
    
    theSession.DeleteUndoMark(markId14, "NX update")
    
    theSession.DeleteUndoMark(markId13, None)
    
    theSession.DeleteUndoMark(markId12, None)
    
    theSession.SetUndoMarkName(markId10, "表达式")
    
    # ----------------------------------------------
    #   菜单：文件(F)->打印(P)...这一段可以删掉
    # ----------------------------------------------
    markId15 = theSession.SetUndoMark(NXOpen.Session.MarkVisibility.Invisible, "起点")
    
    printBuilder1 = workPart.PlotManager.CreatePrintBuilder()
    
    printBuilder1.Copies = 1
    
    printBuilder1.ThinWidth = 4.0
    
    printBuilder1.NormalWidth = 5.0
    
    printBuilder1.ThickWidth = 6.0
    
    printBuilder1.Width2ScaleFactor = 1.0
    
    printBuilder1.Width3ScaleFactor = 1.0
    
    printBuilder1.Width4ScaleFactor = 1.0
    
    printBuilder1.Width5ScaleFactor = 2.0
    
    printBuilder1.Width6ScaleFactor = 2.0
    
    printBuilder1.Width7ScaleFactor = 3.0
    
    printBuilder1.Width8ScaleFactor = 3.0
    
    printBuilder1.Width9ScaleFactor = 3.0
    
    printBuilder1.RasterImages = True
    
    theSession.SetUndoMarkName(markId15, "打印 对话框")
    
    markId16 = theSession.SetUndoMark(NXOpen.Session.MarkVisibility.Invisible, "打印")
    
    theSession.DeleteUndoMark(markId16, None)
    
    markId17 = theSession.SetUndoMark(NXOpen.Session.MarkVisibility.Invisible, "打印")
    
    sheets1 = [NXOpen.NXObject.Null] * 1 
    sheets1[0] = NXOpen.NXObject.Null
    printBuilder1.SourceBuilder.SetSheets(sheets1)
    
    printBuilder1.PrinterText = "导出为WPS PDF"
    
    printBuilder1.Orientation = NXOpen.PrintBuilder.OrientationOption.Landscape
    
    printBuilder1.Paper = NXOpen.PrintBuilder.PaperSize.A4
    
    paper1 = printBuilder1.Paper
    
    nXObject1 = printBuilder1.Commit()
    
    theSession.DeleteUndoMark(markId17, None)
    
    theSession.SetUndoMarkName(markId15, "打印")
    
    printBuilder1.Destroy()
    
    theSession.DeleteUndoMark(markId15, None)
    
    # ----------------------------------------------
    #   菜单：工具(T)->操作记录(J)->停止录制(S)
    # ----------------------------------------------
    
if __name__ == '__main__':
    main()