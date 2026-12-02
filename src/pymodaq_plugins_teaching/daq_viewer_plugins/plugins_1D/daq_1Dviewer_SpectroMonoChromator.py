import numpy as np

from pymodaq_utils.utils import ThreadCommand
from pymodaq_data.data import DataToExport, Axis
from pymodaq_gui.parameter import Parameter

from pymodaq.control_modules.viewer_utility_classes import DAQ_Viewer_base, comon_parameters, main
from pymodaq.utils.data import DataFromPlugins

#  TODO:
#  Replace the following fake import with the import of the real Python wrapper of your instrument. Here we suppose that
#  the wrapper is in the hardware directory, but it could come from an external librairy like pylablib or pymeasure.
from pymodaq_plugins_teaching.hardware.spectrometer import Spectrometer

from pymodaq_plugins_teaching.daq_viewer_plugins.plugins_0D.daq_0Dviewer_PhotoDiodeMonoChromator import DAQ_0DViewer_PhotoDiodeMonoChromator

# TODO:
# (1) change the name of the following class to DAQ_1DViewer_TheNameOfYourChoice
# (2) change the name of this file to daq_1Dviewer_TheNameOfYourChoice ("TheNameOfYourChoice" should be the SAME
#     for the class name and the file name.)
# (3) this file should then be put into the right folder, namely IN THE FOLDER OF THE PLUGIN YOU ARE DEVELOPING:
#     pymodaq_plugins_my_plugin/daq_viewer_plugins/plugins_1D


class DAQ_1DViewer_SpectroMonoChromator(DAQ_0DViewer_PhotoDiodeMonoChromator):
    """ Instrument plugin class for a 1D viewer.
    
    This object inherits all functionalities to communicate with PyMoDAQ’s DAQ_Viewer module through inheritance via
    DAQ_Viewer_base. It makes a bridge between the DAQ_Viewer module and the Python wrapper of a particular instrument.

    Attributes:
    -----------
    controller: object
        The particular object that allow the communication with the hardware, in general a python wrapper around the
         hardware library.
         
    # TODO add your particular attributes here if any

    """


    def grab_data(self, Naverage=1, **kwargs):
        """Start a grab from the detector

        Parameters
        ----------
        Naverage: int
            Number of hardware averaging (if hardware averaging is possible, self.hardware_averaging should be set to
            True in class preamble and you should code this implementation)
        kwargs: dict
            others optionals arguments
        """
        ## TODO for your custom plugin: you should choose EITHER the synchrone or the asynchrone version following

        ##synchrone version (blocking function)
        data_array = self.controller.grab_spectrum()
        axis_array = self.controller.get_wavelength_axis()

        axis = Axis('wavelength', 'nm', axis_array, index=0)
        dwa = DataFromPlugins(name='Spectrum',
                              data=[data_array],
                              labels=['Spectrum',],
                              axes=[axis])

        dwa1 = dwa.vsig[500:550]
        dwa1.name = 'Spectrum_sliced'

        self.dte_signal.emit(DataToExport('MySpectrometer',
                                          data=[dwa, dwa1]))


if __name__ == '__main__':
    main(__file__)
