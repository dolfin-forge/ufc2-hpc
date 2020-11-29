# Code generation format strings for UFC (Unified Form-assembly Code) v. 2.3.0.
# This code is released into the public domain.
#
# The FEniCS Project (http://www.fenicsproject.org/) 2006-2013

function_combined = """\
/// This class defines the interface for a general tensor-valued function.

class %(classname)s : public ufc::function< %(classname)s >
{%(members)s
public:
  using function_type     = %(classname)s;
  using ufc_function_type = ufc::function< %(classname)s >;

public:
  /// Constructor
  %(classname)s::%(classname)s(%(constructor_arguments)s)
    : ufc::function< %(classname)s >()%(initializer_list)s
  {
%(constructor)s
  }

  /// Destructor
  ~%(classname)s()
  {
%(destructor)s
  }

private:
  /// allow ufc_function_type to access private member functions
  friend ufc_function_type;

  /// Evaluate function at given point in cell
  inline void evaluate_impl(double *          values,
                            const double *    coordinates,
                            const ufc::cell & c ) const
  {
%(evaluate)s
  }
};
"""

function_header = """\
/// This class defines the interface for a general tensor-valued function.

class %(classname)s : public ufc::function< %(classname)s >
{%(members)s
public:
  using function_type     = %(classname)s;
  using ufc_function_type = ufc::function< %(classname)s >;

public:
  /// Constructor
  %(classname)s::%(classname)s(%(constructor_arguments)s)
    : ufc::function< %(classname)s >()%(initializer_list)s
  {
%(constructor)s
  }

  /// Destructor
  ~%(classname)s()
  {
%(destructor)s
  }

private:
  /// allow ufc_function_type to access private member functions
  friend ufc_function_type;

  /// Evaluate function at given point in cell
  void evaluate_impl( double *          values,
                      const double *    coordinates,
                      const ufc::cell & c ) const;

};
"""

function_implementation = """\
/// Evaluate function at given point in cell
void evaluate_impl( double *          values,
                    const double *    coordinates,
                    const ufc::cell & c ) const
{
%(evaluate)s
}
"""
